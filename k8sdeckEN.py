import genanki

# Basic card model
model = genanki.Model(
    1607392320,
    'Kubernetes Model EN',
    fields=[
        {'name': 'Question'},
        {'name': 'Answer'},
    ],
    templates=[
        {
            'name': 'Card 1',
            'qfmt': '{{Question}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{Answer}}',
        },
    ])

# 100 Kubernetes questions in English
qa_pairs = [
# Architecture
("Which Kubernetes component is responsible for maintaining the desired state of pods?", "kube-controller-manager"),
("What does etcd store in a Kubernetes cluster?", "The entire cluster state in key-value format"),
("What does the kube-scheduler do?", "Assigns pods to nodes based on resources and affinity"),
("What is a node in Kubernetes?", "A machine (physical or virtual) that runs pods"),
("What does the kubelet do?", "Agent running on each node that manages container execution"),
("What is a namespace?", "A way to isolate and organize cluster resources"),
("What is a Pod?", "The smallest deployable unit in Kubernetes"),
("What is a ReplicaSet?", "Ensures a specified number of pod replicas are running"),
("What is a Deployment?", "Manages ReplicaSets and application updates"),
("What is a StatefulSet?", "Manages stateful applications, keeping identity and storage"),

# kubectl and commands
("Command to list all pods in all namespaces:", "kubectl get pods --all-namespaces"),
("How to apply changes from a YAML manifest?", "kubectl apply -f <file>.yaml"),
("How to delete all resources from a manifest?", "kubectl delete -f <file>.yaml"),
("How to describe a resource?", "kubectl describe <type> <name>"),
("Command to stream logs from a pod:", "kubectl logs -f <pod>"),
("Command to execute a command inside a pod:", "kubectl exec -it <pod> -- <command>"),
("How to change the default namespace?", "kubectl config set-context --current --namespace=<name>"),
("Command to restart a Deployment?", "kubectl rollout restart deployment <name>"),
("How to list cluster events?", "kubectl get events"),
("Command to check client and server Kubernetes versions?", "kubectl version"),

# YAML manifests
("Mandatory fields in every manifest:", "apiVersion, kind, metadata"),
("What does kind: Service mean?", "The resource is a Service"),
("What does metadata.name represent?", "Unique resource name"),
("What is spec?", "Desired specification of the resource"),
("What does restartPolicy: OnFailure mean?", "Restart container only if it fails"),
("What is a selector?", "Label used to associate resources"),
("What is tolerations?", "Allows pods to run on nodes with specific taints"),
("What is affinity?", "Rules for pod scheduling preferences"),
("What does livenessProbe do?", "Checks if a container is alive"),
("What does readinessProbe do?", "Indicates if a container is ready to receive traffic"),

# Networking and Services
("What is a ClusterIP?", "Internal service accessible only within the cluster"),
("What is a NodePort?", "Service accessible from outside on a node's port"),
("What is a LoadBalancer?", "Service exposing app via external load balancer"),
("What is an Ingress?", "Manages HTTP/HTTPS external access"),
("What is kube-proxy?", "Manages networking rules for services"),
("What is a ServiceAccount?", "Identity used by pods to interact with the API"),
("What does a NetworkPolicy do?", "Restricts traffic between pods or namespaces"),
("What is internal DNS in Kubernetes?", "Name resolution service for resources"),
("What is a headless service?", "Service without a cluster IP for direct discovery"),
("What is an ExternalName Service?", "Maps an internal name to an external DNS name"),

# Volumes and Storage
("What is a PersistentVolume (PV)?", "Cluster storage resource"),
("What is a PersistentVolumeClaim (PVC)?", "User request for storage"),
("What is a StorageClass?", "Defines dynamic storage provisioning"),
("What is emptyDir?", "Temporary volume that exists while pod is running"),
("What is hostPath?", "Uses a directory from the node as storage"),
("What is a ConfigMap?", "Stores non-sensitive configuration"),
("What is a Secret?", "Stores sensitive data encoded in base64"),
("What is a projected volume?", "Combines multiple data sources into one volume"),
("What does VolumeMount do?", "Mounts a volume inside a container"),
("What does reclaimPolicy: Retain mean?", "PV is not deleted when PVC is released"),

# Security and RBAC
("What is RBAC?", "Role-Based Access Control"),
("What does a Role do?", "Defines permissions within a namespace"),
("What does a ClusterRole do?", "Defines permissions at the cluster level"),
("What does RoleBinding do?", "Binds a Role to a user/group in a namespace"),
("What does ClusterRoleBinding do?", "Binds a ClusterRole to users/groups at cluster level"),
("What is PodSecurityPolicy?", "Defines security constraints for pods (deprecated in 1.25)"),
("What is SecurityContext?", "Configures permissions and security in containers/pods"),
("What is a ServiceAccount?", "Identity for pods"),
("What is an ImagePullSecret?", "Allows pulling private images"),
("What does runAsNonRoot mean?", "Forces container to run as non-root user"),

# Observability and troubleshooting
("Command to view pod resource usage?", "kubectl top pods"),
("What is kube-state-metrics?", "Exports resource state metrics"),
("What is Metrics Server?", "Collects CPU/memory metrics in the cluster"),
("What is Prometheus?", "Monitoring and metrics collection system"),
("What is Grafana?", "Metrics visualization tool"),
("What is kubectl debug?", "Creates debugging pods"),
("Command to view node details?", "kubectl describe node <name>"),
("How to view YAML of a running resource?", "kubectl get <type> <name> -o yaml"),
("What is a taint?", "Marks a node to prevent scheduling certain pods"),
("What is a toleration?", "Allows a pod to ignore a specific taint"),

# DevOps/SRE practices
("What is an HPA?", "HorizontalPodAutoscaler: adjusts replicas based on metrics"),
("What is a VPA?", "VerticalPodAutoscaler: adjusts pod resources"),
("What is a PDB?", "PodDisruptionBudget: limits voluntary disruptions"),
("What is a CronJob?", "Scheduled job that runs at defined intervals"),
("What is an Init Container?", "Container that runs before main containers"),
("What is a canary deployment?", "Gradual release to a subset of users"),
("What is blue/green deployment?", "Two environments, one live and one on standby for swap"),
("What is rolling update?", "Updates pods gradually without downtime"),
("What is kubectl apply --prune?", "Deletes resources not listed in the manifest"),
("What is helm?", "Package manager for Kubernetes"),
("What is Kustomize?", "Tool to customize YAML manifests"),
("What is ArgoCD?", "GitOps platform for Kubernetes"),
("What is Tekton?", "Framework for CI/CD pipelines in Kubernetes"),
("What is an Operator?", "Extends Kubernetes with CRDs and operational logic"),
("What is a CRD?", "Custom Resource Definition: defines custom resources"),
("What is OPA Gatekeeper?", "Validates cluster policies"),
("What is Kyverno?", "Policy engine for Kubernetes"),
("What is kube-bench?", "Validates security against CIS Benchmark"),
("What is kube-hunter?", "Security scanner for Kubernetes clusters"),
]

# Create deck
deck = genanki.Deck(
    2059400120,
    'Kubernetes 100 Key Questions for DevOps/SRE (EN)'
)

# Add notes
for question, answer in qa_pairs:
    deck.add_note(genanki.Note(
        model=model,
        fields=[question, answer]
    ))

# Export .apkg
genanki.Package(deck).write_to_file('kubernetes_devops_sre_EN.apkg')
print("File generated: kubernetes_devops_sre_EN.apkg")
