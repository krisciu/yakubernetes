"""
Yakub-themed terminology mappings for Kubernetes resources.

This module contains bidirectional mappings between standard Kubernetes
terminology and Yakub Nation of Islam lore-themed equivalents.
"""

# Resource type mappings (Yakub → Kubernetes)
RESOURCE_MAPPINGS = {
    # Core workload resources
    'experiment': 'pod',
    'experiments': 'pods',
    'project': 'deployment',
    'projects': 'deployments',
    'laboratory': 'service',
    'laboratories': 'services',
    'generation': 'replicaset',
    'generations': 'replicasets',
    'task': 'job',
    'tasks': 'jobs',
    'ritual': 'cronjob',
    'rituals': 'cronjobs',
    
    # Cluster organization
    'island': 'namespace',
    'islands': 'namespaces',
    'subject': 'node',
    'subjects': 'nodes',
    'patmos': 'cluster',
    
    # Configuration and storage
    'specimen': 'container',
    'specimens': 'containers',
    'formula': 'configmap',
    'formulas': 'configmaps',
    'sacred-knowledge': 'secret',
    'sacred-knowledges': 'secrets',
    'archive': 'persistentvolume',
    'archives': 'persistentvolumes',
    'archive-claim': 'persistentvolumeclaim',
    'archive-claims': 'persistentvolumeclaims',
    'blueprint': 'configmap',
    'blueprints': 'configmaps',
    
    # Networking
    'gateway': 'ingress',
    'gateways': 'ingresses',
    'pathway': 'networkpolicy',
    'pathways': 'networkpolicies',
    'endpoint': 'endpoint',
    'endpoints': 'endpoints',
    
    # Access control
    'doctrine': 'role',
    'doctrines': 'roles',
    'doctrine-binding': 'rolebinding',
    'doctrine-bindings': 'rolebindings',
    'sacred-account': 'serviceaccount',
    'sacred-accounts': 'serviceaccounts',
    
    # Other resources
    'chronicle': 'event',
    'chronicles': 'events',
    'observation': 'metric',
    'observations': 'metrics',
}

# Action/verb mappings (Yakub → Kubernetes)
ACTION_MAPPINGS = {
    'breed': 'create',
    'manifest': 'create',
    'engineer': 'create',
    'eliminate': 'delete',
    'purge': 'delete',
    'observe': 'get',
    'witness': 'get',
    'inspect': 'describe',
    'examine': 'describe',
    'propagate': 'scale',
    'evolve': 'rollout',
    'transmute': 'apply',
    'modify': 'patch',
    'alter': 'edit',
    'chronicle': 'logs',
    'record': 'logs',
    'access': 'exec',
    'enter': 'exec',
    'transfer': 'cp',
    'expose': 'expose',
    'reveal': 'expose',
}

# Status and state mappings (Kubernetes → Yakub)
STATUS_MAPPINGS = {
    'Running': 'Experimenting',
    'Pending': 'Manifesting',
    'Succeeded': 'Perfected',
    'Failed': 'Corrupted',
    'Unknown': 'Mysterious',
    'Completed': 'Achieved',
    'CrashLoopBackOff': 'Unstable-Specimen',
    'Error': 'Abomination',
    'Terminating': 'Eliminating',
    'ContainerCreating': 'Breeding-Specimen',
    'ImagePullBackOff': 'Formula-Inaccessible',
    'Ready': 'Perfected',
    'NotReady': 'Imperfect',
    'True': 'Blessed',
    'False': 'Cursed',
}

# Common kubectl output terms (Kubernetes → Yakub)
OUTPUT_TERM_MAPPINGS = {
    'pod': 'experiment',
    'pods': 'experiments',
    'deployment': 'project',
    'deployments': 'projects',
    'service': 'laboratory',
    'services': 'laboratories',
    'namespace': 'island',
    'namespaces': 'islands',
    'node': 'subject',
    'nodes': 'subjects',
    'container': 'specimen',
    'containers': 'specimens',
    'replicaset': 'generation',
    'replicasets': 'generations',
    'configmap': 'formula',
    'configmaps': 'formulas',
    'secret': 'sacred-knowledge',
    'secrets': 'sacred-knowledges',
    'job': 'task',
    'jobs': 'tasks',
    'cronjob': 'ritual',
    'cronjobs': 'rituals',
    'ingress': 'gateway',
    'ingresses': 'gateways',
    'persistentvolume': 'archive',
    'persistentvolumes': 'archives',
    'persistentvolumeclaim': 'archive-claim',
    'persistentvolumeclaims': 'archive-claims',
    'endpoint': 'endpoint',
    'endpoints': 'endpoints',
    'networkpolicy': 'pathway',
    'networkpolicies': 'pathways',
    'role': 'doctrine',
    'roles': 'doctrines',
    'rolebinding': 'doctrine-binding',
    'rolebindings': 'doctrine-bindings',
    'serviceaccount': 'sacred-account',
    'serviceaccounts': 'sacred-accounts',
    'event': 'chronicle',
    'events': 'chronicles',
    
    # Common output phrases
    'NAME': 'DESIGNATION',
    'READY': 'PERFECTION',
    'STATUS': 'STATE',
    'RESTARTS': 'RESURRECTIONS',
    'AGE': 'DURATION',
    'NAMESPACE': 'ISLAND',
    'NODE': 'SUBJECT',
    'IP': 'COORDINATES',
    'CLUSTER-IP': 'PATMOS-COORDINATES',
    'EXTERNAL-IP': 'OUTER-COORDINATES',
    'PORT(S)': 'PORTAL(S)',
    'SELECTOR': 'IDENTIFIER',
    'TYPE': 'CLASSIFICATION',
    'AVAILABLE': 'MANIFESTED',
    'DESIRED': 'INTENDED',
    'CURRENT': 'EXISTING',
    'UP-TO-DATE': 'EVOLVED',
}

# Common messages and phrases (Kubernetes → Yakub)
MESSAGE_MAPPINGS = {
    'created': 'manifested',
    'deleted': 'eliminated',
    'scaled': 'propagated',
    'updated': 'evolved',
    'applied': 'transmuted',
    'patched': 'modified',
    'error': 'abomination',
    'warning': 'omen',
    'successfully': 'triumphantly',
    'failed': 'corrupted',
    'No resources found': 'No experiments detected',
    'not found': 'does not exist in this realm',
    'already exists': 'has already been manifested',
    'Forbidden': 'Sacred knowledge forbidden',
    'Unauthorized': 'Lacking sacred authority',
}


def get_reverse_mapping(mapping_dict):
    """Create a reverse mapping dictionary."""
    return {v: k for k, v in mapping_dict.items()}


# Create reverse mappings for translating kubectl output back to Yakub terms
REVERSE_RESOURCE_MAPPINGS = get_reverse_mapping(RESOURCE_MAPPINGS)
REVERSE_ACTION_MAPPINGS = get_reverse_mapping(ACTION_MAPPINGS)
REVERSE_STATUS_MAPPINGS = get_reverse_mapping(STATUS_MAPPINGS)

