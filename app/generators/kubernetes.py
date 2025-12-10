def generate_kubernetes() -> str:
    return '''
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: autodeploy-app
    spec:
      replicas: 2
      selector:
        matchLabels:
          app: autodeploy-app
      template:
        metadata:
          labels:
            app: autodeploy-app
        spec:
          containers:
            - name: app
              image: your-docker-image:latest
              ports:
                - containerPort: 8000
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: autodeploy-service
    spec:
      type: ClusterIP
      selector:
        app: autodeploy-app
      ports:
        - port: 80
          targetPort: 8000
    '''
