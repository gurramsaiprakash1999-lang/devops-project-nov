# Technical Hub Portal on Kubernetes

A minimal Kubernetes deployment for the Flask application in `app.py`. The repository includes a `Dockerfile` and `k8s.yaml` with a two-replica Deployment and a NodePort Service on port `30300`.

## Run with Minikube

From the repository root:

```bash
minikube start
 docker build -t webapp:latest .
minikube image load webapp:latest
kubectl apply -f k8s.yaml
kubectl rollout status deployment/webapp-deployment
minikube service webapp-service --url
```

Open the URL printed by the final command. The manifest uses `imagePullPolicy: Never`, so the image must already be available in Minikube; `minikube image load` does that. Rebuild and reload the image after changing the application:

```bash
docker build -t webapp:latest .
minikube image load webapp:latest
kubectl rollout restart deployment/webapp-deployment
kubectl rollout status deployment/webapp-deployment
```

## Run on another Kubernetes cluster

Build and push `webapp:latest` to a registry accessible by the cluster, update the image in `k8s.yaml` to that registry-qualified image, and set `imagePullPolicy` to `IfNotPresent` (or `Always` if appropriate). Then deploy with:

```bash
kubectl apply -f k8s.yaml
kubectl get deployments,services
```

The Service is a NodePort Service on `30300`. Access it at `http://<node-ip>:30300` if the cluster network permits NodePort traffic.

## Remove the deployment

```bash
kubectl delete -f k8s.yaml
```
