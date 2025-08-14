import random
import genanki

# ============================================================
# Utility to build MCQ cards (compatible with add-on 1566095810)
# The add-on expects:
# Front field => Question + options each on its own line; correct starts with "*"
# Back field  => Optional explanation
# ============================================================

def build_mcq_front(question, correct, distractor_pool, k=3, rng=None):
    rng = rng or random
    # pick k distinct distractors that are not the correct answer
    choices = [d for d in distractor_pool if d != correct]
    distractors = rng.sample(choices, k=min(k, len(choices)))
    # assemble (text, is_correct) then shuffle
    options = [(correct, True)] + [(d, False) for d in distractors]
    rng.shuffle(options)
    # render with * on the correct one
    lines = [question] + [("*" + t) if is_ok else t for (t, is_ok) in options]
    return "\n".join(lines)

def make_deck(deck_id, deck_name, model_id, model_name, qa_pairs, seed=42):
    rng = random.Random(seed)
    # prepare the distractor pool from all answers
    pool = [a for _, a in qa_pairs]
    # Anki model (Front/Back)
    model = genanki.Model(
        model_id,
        model_name,
        fields=[
            {'name': 'Front'},
            {'name': 'Back'},
        ],
        templates=[{
            'name': 'MCQ',
            'qfmt': '{{Front}}',
            'afmt': '{{Front}}<hr id="answer">{{Back}}',
        }],
        css="""
.card { font-family: -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif; font-size: 18px; line-height: 1.4; }
pre, code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
ul{margin:0;padding-left:1.2em}
"""
    )

    deck = genanki.Deck(deck_id, deck_name)

    for q, a in qa_pairs:
        front = build_mcq_front(q, a, pool, k=3, rng=rng)
        back = a  # minimal explanation; you can expand per-item if you like
        note = genanki.Note(model=model, fields=[front, back])
        deck.add_note(note)

    return deck

# ============================================================
# 100 ES questions (q, a)
# ============================================================
qa_es = [
# Arquitectura
("¿Qué componente de Kubernetes es responsable de mantener el estado deseado de los pods?", "kube-controller-manager"),
("¿Qué almacena etcd en un clúster de Kubernetes?", "El estado de todo el clúster en formato clave-valor"),
("¿Qué hace el kube-scheduler?", "Asigna pods a nodos según recursos y afinidad"),
("¿Qué es un nodo en Kubernetes?", "Una máquina (física o virtual) que ejecuta pods"),
("¿Qué hace el kubelet?", "Agente en cada nodo que gestiona ejecución de contenedores"),
("¿Qué es un namespace?", "Mecanismo para aislar y organizar recursos"),
("¿Qué es un Pod?", "La unidad más pequeña desplegable en Kubernetes"),
("¿Qué es un ReplicaSet?", "Asegura un número específico de réplicas de un pod"),
("¿Qué es un Deployment?", "Gestiona ReplicaSets y actualizaciones"),
("¿Qué es un StatefulSet?", "Gestiona apps con estado manteniendo identidad y almacenamiento"),

# kubectl y comandos
("Comando para listar pods en todos los namespaces:", "kubectl get pods --all-namespaces"),
("¿Cómo aplicar cambios desde un manifiesto YAML?", "kubectl apply -f <archivo>.yaml"),
("¿Cómo borrar todos los recursos de un manifiesto?", "kubectl delete -f <archivo>.yaml"),
("¿Cómo describir un recurso?", "kubectl describe <tipo> <nombre>"),
("Comando para ver logs en tiempo real de un Pod:", "kubectl logs -f <pod>"),
("Comando para ejecutar un comando dentro de un Pod:", "kubectl exec -it <pod> -- <comando>"),
("¿Cómo cambiar el namespace por defecto?", "kubectl config set-context --current --namespace=<nombre>"),
("¿Comando para reiniciar un Deployment?", "kubectl rollout restart deployment <nombre>"),
("¿Cómo listar eventos del clúster?", "kubectl get events"),
("¿Comando para ver versión de cliente y servidor Kubernetes?", "kubectl version"),

# Manifiestos YAML
("Campos obligatorios en todo manifiesto:", "apiVersion, kind, metadata"),
("¿Qué indica kind: Service?", "Que el recurso es un Service"),
("¿Qué representa metadata.name?", "Nombre único del recurso"),
("¿Qué es spec?", "Especificación deseada del recurso"),
("¿Qué significa restartPolicy: OnFailure?", "Reinicia el contenedor solo si falla"),
("¿Qué es un selector?", "Etiqueta usada para asociar recursos"),
("¿Qué es tolerations?", "Permite a pods correr en nodos con taints específicos"),
("¿Qué es affinity?", "Reglas de preferencia de ubicación de pods"),
("¿Qué hace livenessProbe?", "Comprueba si un contenedor está vivo"),
("¿Qué hace readinessProbe?", "Indica si un contenedor está listo para tráfico"),

# Networking y Services
("¿Qué es un ClusterIP?", "Service interno accesible solo dentro del clúster"),
("¿Qué es un NodePort?", "Service accesible desde fuera en un puerto del nodo"),
("¿Qué es un LoadBalancer?", "Service que expone usando un balanceador externo"),
("¿Qué es un Ingress?", "Gestiona acceso HTTP/HTTPS externo"),
("¿Qué es kube-proxy?", "Gestiona reglas de red para Services"),
("¿Qué es una ServiceAccount?", "Identidad usada por pods para la API"),
("¿Qué hace una NetworkPolicy?", "Restringe tráfico entre pods/namespaces"),
("¿Qué es el DNS interno?", "Resolución de nombres para recursos del clúster"),
("¿Qué es un headless Service?", "Service sin IP de clúster para descubrimiento directo"),
("¿Qué es un ExternalName Service?", "Mapea un nombre interno a un DNS externo"),

# Volúmenes y almacenamiento
("¿Qué es un PersistentVolume (PV)?", "Recurso de almacenamiento del clúster"),
("¿Qué es un PersistentVolumeClaim (PVC)?", "Solicitud de almacenamiento por un usuario"),
("¿Qué es un StorageClass?", "Define aprovisionamiento dinámico de almacenamiento"),
("¿Qué es emptyDir?", "Volumen temporal que vive mientras el pod vive"),
("¿Qué es hostPath?", "Usa un directorio del nodo como almacenamiento"),
("¿Qué es un ConfigMap?", "Config no sensible"),
("¿Qué es un Secret?", "Datos sensibles codificados en base64"),
("¿Qué es un projected volume?", "Combina varias fuentes en un solo volumen"),
("¿Qué hace VolumeMount?", "Monta un volumen dentro de un contenedor"),
("¿Qué significa reclaimPolicy: Retain?", "El PV no se borra al liberar el PVC"),

# Seguridad y RBAC
("¿Qué es RBAC?", "Control de acceso basado en roles"),
("¿Qué hace un Role?", "Permisos dentro de un namespace"),
("¿Qué hace un ClusterRole?", "Permisos a nivel de clúster"),
("¿Qué hace un RoleBinding?", "Asocia un Role a usuarios/grupos en un namespace"),
("¿Qué hace un ClusterRoleBinding?", "Asocia un ClusterRole a usuarios/grupos a nivel clúster"),
("¿Qué es PodSecurityPolicy?", "Restricciones de seguridad para pods (deprecado en 1.25)"),
("¿Qué es SecurityContext?", "Permisos y seguridad en contenedores/pods"),
("¿Qué es una ServiceAccount?", "Identidad para pods"),
("¿Qué es ImagePullSecret?", "Permite descargar imágenes privadas"),
("¿Qué significa runAsNonRoot?", "Fuerza ejecución como usuario no root"),

# Observabilidad y troubleshooting
("¿Comando para ver métricas de pods?", "kubectl top pods"),
("¿Qué es kube-state-metrics?", "Exporta métricas del estado de recursos"),
("¿Qué es Metrics Server?", "Recolecta métricas de CPU/memoria"),
("¿Qué es Prometheus?", "Monitoreo y recolección de métricas"),
("¿Qué es Grafana?", "Visualización de métricas"),
("¿Qué es kubectl debug?", "Crea pods de depuración"),
("¿Comando para ver detalles de un nodo?", "kubectl describe node <nombre>"),
("¿Cómo ver el YAML de un recurso en ejecución?", "kubectl get <tipo> <nombre> -o yaml"),
("¿Qué es un taint?", "Marca un nodo para evitar ciertos pods"),
("¿Qué es una toleration?", "Permite a un pod ignorar un taint"),

# Prácticas DevOps/SRE
("¿Qué es un HPA?", "HorizontalPodAutoscaler: ajusta réplicas según métricas"),
("¿Qué es un VPA?", "VerticalPodAutoscaler: ajusta recursos de pods"),
("¿Qué es un PDB?", "PodDisruptionBudget: limita interrupciones voluntarias"),
("¿Qué es un CronJob?", "Job programado en intervalos definidos"),
("¿Qué es un Init Container?", "Contenedor que corre antes de los principales"),
("¿Qué es canary deployment?", "Despliegue gradual para subconjunto de usuarios"),
("¿Qué es blue/green deployment?", "Dos entornos; uno activo y otro listo para swap"),
("¿Qué es rolling update?", "Actualiza pods gradualmente sin downtime"),
("¿Qué es kubectl apply --prune?", "Elimina recursos no listados en el manifiesto"),
("¿Qué es Helm?", "Gestor de paquetes para Kubernetes"),
("¿Qué es Kustomize?", "Personalización de YAML sin plantillas"),
("¿Qué es ArgoCD?", "Plataforma GitOps para Kubernetes"),
("¿Qué es Tekton?", "Framework de CI/CD en Kubernetes"),
("¿Qué es un Operator?", "Extiende Kubernetes con CRDs y lógica operativa"),
("¿Qué es un CRD?", "Custom Resource Definition"),
("¿Qué es OPA Gatekeeper?", "Valida políticas en el clúster"),
("¿Qué es Kyverno?", "Motor de políticas para Kubernetes"),
("¿Qué es kube-bench?", "Valida seguridad según CIS Benchmark"),
("¿Qué es kube-hunter?", "Escáner de seguridad para clústeres Kubernetes"),
]

# ============================================================
# 100 EN questions (q, a)
# ============================================================
qa_en = [
# Architecture
("Which Kubernetes component maintains the desired state of pods?", "kube-controller-manager"),
("What does etcd store in a Kubernetes cluster?", "Entire cluster state in key-value form"),
("What does the kube-scheduler do?", "Assigns pods to nodes based on resources and affinity"),
("What is a node in Kubernetes?", "A machine (physical or virtual) that runs pods"),
("What does the kubelet do?", "Agent on each node managing container execution"),
("What is a namespace?", "Mechanism to isolate and organize resources"),
("What is a Pod?", "Smallest deployable unit in Kubernetes"),
("What is a ReplicaSet?", "Ensures a specified number of pod replicas"),
("What is a Deployment?", "Manages ReplicaSets and application updates"),
("What is a StatefulSet?", "Manages stateful apps preserving identity and storage"),

# kubectl and commands
("Command to list pods across all namespaces:", "kubectl get pods --all-namespaces"),
("How to apply changes from a YAML manifest?", "kubectl apply -f <file>.yaml"),
("How to delete all resources from a manifest?", "kubectl delete -f <file>.yaml"),
("How to describe a resource?", "kubectl describe <type> <name>"),
("Command to stream logs from a pod:", "kubectl logs -f <pod>"),
("Command to exec inside a pod:", "kubectl exec -it <pod> -- <command>"),
("How to change the default namespace?", "kubectl config set-context --current --namespace=<name>"),
("Command to restart a Deployment?", "kubectl rollout restart deployment <name>"),
("How to list cluster events?", "kubectl get events"),
("Command to check client and server versions?", "kubectl version"),

# YAML manifests
("Mandatory fields in every manifest:", "apiVersion, kind, metadata"),
("What does kind: Service mean?", "The resource is a Service"),
("What does metadata.name represent?", "Unique resource name"),
("What is spec?", "Desired specification of the resource"),
("What does restartPolicy: OnFailure mean?", "Restart the container only if it fails"),
("What is a selector?", "Label used to associate resources"),
("What is tolerations?", "Allows pods on nodes with specific taints"),
("What is affinity?", "Rules for pod scheduling preferences"),
("What does livenessProbe do?", "Checks if a container is alive"),
("What does readinessProbe do?", "Indicates if a container is ready for traffic"),

# Networking and Services
("What is a ClusterIP?", "Internal service reachable only within the cluster"),
("What is a NodePort?", "Service reachable externally on a node port"),
("What is a LoadBalancer?", "Service exposing app via external load balancer"),
("What is an Ingress?", "Manages external HTTP/HTTPS access"),
("What is kube-proxy?", "Manages networking rules for Services"),
("What is a ServiceAccount?", "Identity used by pods to access the API"),
("What does a NetworkPolicy do?", "Restricts traffic between pods/namespaces"),
("What is internal DNS in Kubernetes?", "Name resolution for cluster resources"),
("What is a headless Service?", "Service without cluster IP for direct discovery"),
("What is an ExternalName Service?", "Maps an internal name to an external DNS name"),

# Volumes and Storage
("What is a PersistentVolume (PV)?", "Cluster storage resource"),
("What is a PersistentVolumeClaim (PVC)?", "User request for storage"),
("What is a StorageClass?", "Defines dynamic storage provisioning"),
("What is emptyDir?", "Ephemeral volume that lasts while the pod runs"),
("What is hostPath?", "Uses a node directory as storage"),
("What is a ConfigMap?", "Holds non-sensitive configuration"),
("What is a Secret?", "Holds sensitive data base64-encoded"),
("What is a projected volume?", "Combines multiple sources into one volume"),
("What does VolumeMount do?", "Mounts a volume inside a container"),
("What does reclaimPolicy: Retain mean?", "PV is not deleted when PVC is released"),

# Security and RBAC
("What is RBAC?", "Role-Based Access Control"),
("What does a Role do?", "Defines permissions within a namespace"),
("What does a ClusterRole do?", "Defines permissions at cluster scope"),
("What does a RoleBinding do?", "Binds a Role to users/groups in a namespace"),
("What does a ClusterRoleBinding do?", "Binds a ClusterRole cluster-wide"),
("What is PodSecurityPolicy?", "Security constraints for pods (deprecated in 1.25)"),
("What is SecurityContext?", "Configures permissions/security for containers/pods"),
("What is a ServiceAccount?", "Identity for pods"),
("What is an ImagePullSecret?", "Allows pulling private images"),
("What does runAsNonRoot mean?", "Force container to run as non-root user"),

# Observability and troubleshooting
("Command to view pod metrics:", "kubectl top pods"),
("What is kube-state-metrics?", "Exports resource state metrics"),
("What is Metrics Server?", "Collects CPU/memory metrics"),
("What is Prometheus?", "Monitoring and metrics collection system"),
("What is Grafana?", "Visualization for metrics"),
("What is kubectl debug?", "Creates ephemeral debug pods"),
("Command to view node details:", "kubectl describe node <name>"),
("How to view the YAML of a resource?", "kubectl get <type> <name> -o yaml"),
("What is a taint?", "Marks a node to repel certain pods"),
("What is a toleration?", "Lets a pod tolerate a specific taint"),

# DevOps/SRE practices
("What is an HPA?", "HorizontalPodAutoscaler scaling replicas by metrics"),
("What is a VPA?", "VerticalPodAutoscaler adjusting pod resources"),
("What is a PDB?", "PodDisruptionBudget limiting voluntary disruptions"),
("What is a CronJob?", "Scheduled job at defined intervals"),
("What is an Init Container?", "Container that runs before main containers"),
("What is a canary deployment?", "Gradual rollout to a subset of users"),
("What is blue/green deployment?", "Two environments; switch traffic between them"),
("What is a rolling update?", "Gradually updating pods without downtime"),
("What is kubectl apply --prune?", "Deletes resources not listed in the manifest"),
("What is Helm?", "Package manager for Kubernetes"),
("What is Kustomize?", "YAML customization without templates"),
("What is ArgoCD?", "GitOps controller for Kubernetes"),
("What is Tekton?", "Kubernetes-native CI/CD framework"),
("What is an Operator?", "Extends K8s via CRDs + controller logic"),
("What is a CRD?", "Custom Resource Definition"),
("What is OPA Gatekeeper?", "Policy validation for clusters"),
("What is Kyverno?", "Policy engine for Kubernetes"),
("What is kube-bench?", "Security checks per CIS Benchmark"),
("What is kube-hunter?", "Kubernetes security scanner"),
]

# ============================================================
# Build and write both decks
# ============================================================
if __name__ == "__main__":
    # Spanish deck
    deck_es = make_deck(
        deck_id=2059401101,
        deck_name="Kubernetes 100 MCQ (ES) – DevOps/SRE",
        model_id=1607392401,
        model_name="Kubernetes MCQ ES",
        qa_pairs=qa_es,
        seed=1234,
    )
    genanki.Package(deck_es).write_to_file("Kubernetes_100_MC_ES.apkg")

    # English deck
    deck_en = make_deck(
        deck_id=2059401102,
        deck_name="Kubernetes 100 MCQ (EN) – DevOps/SRE",
        model_id=1607392402,
        model_name="Kubernetes MCQ EN",
        qa_pairs=qa_en,
        seed=5678,
    )
    genanki.Package(deck_en).write_to_file("Kubernetes_100_MC_EN.apkg")

    print("Generated: Kubernetes_100_MC_ES.apkg, Kubernetes_100_MC_EN.apkg")
