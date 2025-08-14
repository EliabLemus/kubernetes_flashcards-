import genanki

# Modelo básico para tarjetas
model = genanki.Model(
    1607392319,
    'Kubernetes Model',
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

# 100 preguntas clave de Kubernetes
qa_pairs = [
# Arquitectura
("¿Qué componente de Kubernetes es responsable de mantener el estado deseado de los pods?", "kube-controller-manager"),
("¿Qué almacena etcd en un cluster de Kubernetes?", "El estado de todo el clúster en formato clave-valor"),
("¿Qué hace el kube-scheduler?", "Asigna pods a nodos según recursos y afinidad"),
("¿Qué es un nodo en Kubernetes?", "Una máquina (física o virtual) que ejecuta pods"),
("¿Qué hace el kubelet?", "Agente que corre en cada nodo y gestiona la ejecución de contenedores"),
("¿Qué es un namespace?", "Una forma de aislar y organizar recursos en el clúster"),
("¿Qué es un Pod?", "La unidad más pequeña desplegable en Kubernetes"),
("¿Qué es un ReplicaSet?", "Asegura que exista un número específico de réplicas de un pod"),
("¿Qué es un Deployment?", "Gestiona ReplicaSets y actualizaciones de aplicaciones"),
("¿Qué es un StatefulSet?", "Gestiona aplicaciones con estado, manteniendo identidad y almacenamiento"),

# kubectl y comandos
("Comando para listar todos los pods en todos los namespaces:", "kubectl get pods --all-namespaces"),
("¿Cómo aplicar cambios en un manifiesto YAML?", "kubectl apply -f <archivo>.yaml"),
("¿Cómo borrar todos los recursos definidos en un manifiesto?", "kubectl delete -f <archivo>.yaml"),
("¿Cómo describir un recurso?", "kubectl describe <tipo> <nombre>"),
("Comando para ver logs en tiempo real de un Pod:", "kubectl logs -f <pod>"),
("Comando para ejecutar un comando dentro de un Pod:", "kubectl exec -it <pod> -- <comando>"),
("¿Cómo cambiar de namespace por defecto?", "kubectl config set-context --current --namespace=<nombre>"),
("¿Comando para reiniciar un Deployment?", "kubectl rollout restart deployment <nombre>"),
("¿Cómo listar eventos del clúster?", "kubectl get events"),
("¿Comando para verificar versión del cliente y servidor Kubernetes?", "kubectl version"),

# Manifiestos YAML
("Campo obligatorio en todo manifiesto:", "apiVersion, kind, metadata"),
("¿Qué significa kind: Service?", "Que el recurso es un Service"),
("¿Qué indica metadata.name?", "Nombre único del recurso"),
("¿Qué es spec?", "Especificaciones deseadas del recurso"),
("¿Qué significa restartPolicy: OnFailure?", "Reinicia contenedor solo si falla"),
("¿Qué es un selector?", "Etiqueta usada para asociar recursos"),
("¿Qué es tolerations?", "Permite a pods correr en nodos con taints específicos"),
("¿Qué es affinity?", "Reglas para preferencia de ubicación de pods"),
("¿Qué hace livenessProbe?", "Comprueba si un contenedor está vivo"),
("¿Qué hace readinessProbe?", "Indica si un contenedor está listo para recibir tráfico"),

# Networking y Services
("¿Qué es un ClusterIP?", "Service interno accesible solo dentro del clúster"),
("¿Qué es un NodePort?", "Service accesible desde fuera en un puerto del nodo"),
("¿Qué es un LoadBalancer?", "Service que expone la app usando un balanceador externo"),
("¿Qué es un Ingress?", "Recurso para gestionar acceso HTTP/HTTPS externo"),
("¿Qué es kube-proxy?", "Gestiona reglas de red para servicios"),
("¿Qué es un ServiceAccount?", "Identidad usada por pods para interactuar con la API"),
("¿Qué hace un NetworkPolicy?", "Restringe el tráfico entre pods o namespaces"),
("¿Qué es DNS interno en Kubernetes?", "Servicio de resolución de nombres para recursos"),
("¿Qué es headless service?", "Service sin IP de clúster, usado para descubrimiento directo"),
("¿Qué es ExternalName Service?", "Mapea un nombre interno a un nombre DNS externo"),

# Volúmenes y almacenamiento
("¿Qué es un PersistentVolume (PV)?", "Recurso de almacenamiento en el clúster"),
("¿Qué es un PersistentVolumeClaim (PVC)?", "Solicitud de almacenamiento por un usuario"),
("¿Qué es un StorageClass?", "Define cómo se aprovisiona almacenamiento dinámicamente"),
("¿Qué es emptyDir?", "Volumen temporal que vive mientras el pod vive"),
("¿Qué es hostPath?", "Usa un directorio del nodo como almacenamiento"),
("¿Qué es ConfigMap?", "Almacena configuración no sensible"),
("¿Qué es Secret?", "Almacena datos sensibles codificados en base64"),
("¿Qué es projected volume?", "Combina varios orígenes de datos en un solo volumen"),
("¿Qué hace VolumeMount?", "Monta un volumen dentro de un contenedor"),
("¿Qué significa reclaimPolicy: Retain?", "PV no se borra al liberar el PVC"),

# Seguridad y RBAC
("¿Qué es RBAC?", "Role-Based Access Control"),
("¿Qué hace un Role?", "Define permisos dentro de un namespace"),
("¿Qué hace un ClusterRole?", "Define permisos a nivel de clúster"),
("¿Qué hace RoleBinding?", "Asocia un Role a un usuario/grupo en un namespace"),
("¿Qué hace ClusterRoleBinding?", "Asocia un ClusterRole a usuarios/grupos a nivel clúster"),
("¿Qué es PodSecurityPolicy?", "Define restricciones de seguridad para pods (deprecated en 1.25)"),
("¿Qué es SecurityContext?", "Configura permisos y seguridad en contenedores/pods"),
("¿Qué es una ServiceAccount?", "Identidad para pods"),
("¿Qué es ImagePullSecret?", "Permite descargar imágenes privadas"),
("¿Qué significa runAsNonRoot?", "Fuerza ejecución del contenedor como usuario no root"),

# Observabilidad y troubleshooting
("¿Comando para ver métricas de uso de pods?", "kubectl top pods"),
("¿Qué es kube-state-metrics?", "Exporta métricas de estado de recursos"),
("¿Qué es Metrics Server?", "Recolecta métricas de CPU/memoria en el clúster"),
("¿Qué es Prometheus?", "Sistema de monitoreo y recolección de métricas"),
("¿Qué es Grafana?", "Herramienta de visualización de métricas"),
("¿Qué es kubectl debug?", "Crea pods de depuración"),
("¿Comando para ver detalles de un nodo?", "kubectl describe node <nombre>"),
("¿Cómo ver YAML de un recurso en ejecución?", "kubectl get <tipo> <nombre> -o yaml"),
("¿Qué es taint?", "Marca un nodo para evitar que ciertos pods se programen en él"),
("¿Qué es toleration?", "Permite a un pod ignorar un taint específico"),

# Prácticas DevOps/SRE
("¿Qué es un HPA?", "HorizontalPodAutoscaler: ajusta réplicas según métricas"),
("¿Qué es un VPA?", "VerticalPodAutoscaler: ajusta recursos de pods"),
("¿Qué es un PDB?", "PodDisruptionBudget: limita interrupciones voluntarias"),
("¿Qué es un CronJob?", "Job programado para correr en intervalos definidos"),
("¿Qué es un Init Container?", "Contenedor que corre antes de los contenedores principales"),
("¿Qué es canary deployment?", "Despliegue gradual a un subconjunto de usuarios"),
("¿Qué es blue/green deployment?", "Dos entornos, uno activo y otro en espera para swap"),
("¿Qué es rolling update?", "Actualiza pods de forma gradual sin downtime"),
("¿Qué es kubectl apply --prune?", "Elimina recursos no listados en el manifiesto"),
("¿Qué es helm?", "Gestor de paquetes para Kubernetes"),
("¿Qué es Kustomize?", "Herramienta para personalizar manifiestos YAML"),
("¿Qué es ArgoCD?", "Plataforma GitOps para Kubernetes"),
("¿Qué es Tekton?", "Framework para pipelines CI/CD en Kubernetes"),
("¿Qué es un Operator?", "Extiende Kubernetes con CRDs y lógica operativa"),
("¿Qué es CRD?", "Custom Resource Definition: define recursos personalizados"),
("¿Qué es OPA Gatekeeper?", "Valida políticas en el clúster"),
("¿Qué es Kyverno?", "Motor de políticas para Kubernetes"),
("¿Qué es kube-bench?", "Herramienta para validar seguridad según CIS Benchmark"),
("¿Qué es kube-hunter?", "Escáner de seguridad para clústeres Kubernetes"),
]

# Crear deck
deck = genanki.Deck(
    2059400110,
    'Kubernetes 100 preguntas clave para DevOps/SRE'
)

# Agregar notas
for question, answer in qa_pairs:
    deck.add_note(genanki.Note(
        model=model,
        fields=[question, answer]
    ))

# Exportar a .apkg
genanki.Package(deck).write_to_file('kubernetes_devops_sre.apkg')
print("Archivo generado: kubernetes_devops_sre.apkg")
