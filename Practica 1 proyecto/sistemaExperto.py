# MODULO ONTOLOGICO

from rdflib import Graph, Namespace, Literal, URIRef
from rdflib.namespace import RDF, RDFS, XSD, FOAF, DC

g = Graph()
N = Namespace("http://namespace-de-keko-jones.com#")

# Clases principales
classes = [
    (N.Technology, RDF.type, RDFS.Class),
    (N.PriorityMetric, RDF.type, RDFS.Class),
    (N.DeploymentModel, RDF.type, RDFS.Class),
    (N.Workload, RDF.type, RDFS.Class),
    (N.Service, RDF.type, RDFS.Class),
    (N.ComputeService, RDFS.subClassOf, N.Service),
    (N.StorageService, RDFS.subClassOf, N.Service),
    (N.DatabaseService, RDFS.subClassOf, N.Service),
    (N.AIService, RDFS.subClassOf, N.Service),
    (N.SupportService, RDFS.subClassOf, N.Service),
]

for c in classes:
    g.add(c)

# Propiedades generales
properties = [
    (N.enhances, RDFS.domain, N.SupportService),
    (N.enhances, RDFS.range, N.PriorityMetric),

    (N.compromises, RDFS.domain, N.SupportService),
    (N.compromises, RDFS.range, N.PriorityMetric),

    (N.compatible_with, RDFS.domain, N.Service),
    (N.compatible_with, RDFS.range, N.Service),

    (N.requires, RDFS.subPropertyOf, N.compatible_with),
    (N.requires, RDFS.domain, N.Service),
    (N.requires, RDFS.range, N.Service),

    (N.uses, RDFS.domain, N.Service),
    (N.uses, RDFS.range, N.Technology),

    (N.handles_workload, RDFS.domain, N.Service),
    (N.handles_workload, RDFS.range, N.Workload),

    (N.supports_deployment, RDFS.domain, N.Service),
    (N.supports_deployment, RDFS.range, N.DeploymentModel),

    (N.supports_technology, RDFS.domain, N.Service),
    (N.supports_technology, RDFS.range, N.Technology),

    (N.service_type, RDFS.domain, N.Service),
    (N.service_type, RDFS.range, XSD.string)
]

for p in properties:
    g.add(p)

# Propiedades cuantitativas
metrics = [
    (N.has_throughput, RDF.type, RDF.Property), # Float between 1000 and 100_000_000, more means higher scalability.
    (N.has_throughput, RDFS.domain, N.Service),

    (N.has_concurrency, RDF.type, RDF.Property), # Integer between 1 and 1000, more means higher scalability and less cost.
    (N.has_concurrency, RDFS.domain, N.Service),

    (N.has_unitary_cost, RDF.type, RDF.Property), # Float between 0.005 and 10. More means higher cost.
    (N.has_unitary_cost, RDFS.domain, N.Service),

    (N.has_uptime, RDF.type, RDF.Property), # Float between 1 and 100. More means higher availability.
    (N.has_uptime, RDFS.domain, N.Service),

    (N.has_presence_points, RDF.type, RDF.Property), # Integer from 1 to 16. More means higher availability and less security.
    (N.has_presence_points, RDFS.domain, N.Service),

    (N.has_security_rating, RDF.type, RDF.Property), # Float between 1 and 100. More means higher security.
    (N.has_security_rating, RDFS.domain, N.Service),

    (N.has_objective, RDFS.domain, N.PriorityMetric)
]

for m in metrics:
    g.add(m)

# Instancias de métricas de prioridad y objetivos.
priority_metrics = [("Cost", 'minimize'), ("Availability", 'maximize'), ("Scalability", 'maximize'), ("Security", 'maximize')]
for pm, objective in priority_metrics:
    g.add((N[pm], N.has_objective, Literal(objective)))

services = [
    # --- Compute ---
    ("EC2", "Compute", 50_000_000, 1000, 0.1, 99.99, 16, 90, [],
     ["Web Applications", "Backend Services", "High Performance Computing", "Video Games", "Machine Learning"],
     "Scalable virtual servers in the cloud with full control over compute resources."),
    ("Lambda", "Compute", 10_000_000, 500, 0.02, 99.95, 12, 85, [],
     ["Event driven Apps", "Backend Services", "IoT", "Automation"],
     "Serverless compute service that runs code in response to events."),
    ("ECS", "Compute", 20_000_000, 800, 0.05, 99.95, 14, 88, [],
     ["Microservices", "Web Applications", "Backend Services", "Data Processing", "Automation"],
     "Container orchestration service for running Docker containers at scale."),
    ("EKS", "Compute", 15_000_000, 700, 0.06, 99.95, 14, 87, [],
     ["Microservices", "Backend Services", "Web Applications", "Data Processing", "Video Games"],
     "Managed Kubernetes service for deploying and managing containerized apps."),
    ("Fargate", "Compute", 12_000_000, 650, 0.08, 99.95, 14, 86, ["ECS"],
     ["Backend Services", "Web Applications", "Automation"],
     "Serverless engine for containers, running without managing servers."),
    ("Batch", "Compute", 8_000_000, 500, 0.07, 99.95, 12, 84, ["EC2"],
     ["High Performance Computing", "Data Analysis", "E-commerce", "Machine Learning"],
     "Batch computing service for efficiently running large-scale parallel jobs."),
    ("Lightsail", "Compute", 5_000_000, 400, 0.05, 99.9, 10, 80, [],
     ["Web Applications", "Blogs", "E-commerce"],
     "Simplified VPS hosting for small applications and websites."),
    ("API Gateway", "Compute", 25_000_000, 900, 0.03, 99.95, 14, 88, ["Lambda", "EC2"],
     ["Backend Services", "Video Games", "Automation"],
     "Fully managed service to create, deploy, and manage APIs."),

    # --- Storage ---
    ("S3", "Storage", 100_000_000, 800, 0.023, 99.99, 16, 92, [],
     ["Data Lake", "Data Analysis", "Backup", "Web Applications", "Media Streaming", "IoT"],
     "Object storage for any type of data with virtually unlimited scalability."),
    ("EBS", "Storage", 20_000_000, 400, 0.05, 99.95, 12, 88, ["EC2"],
     ["Transactional Systems", "Databases", "Business Applications",],
     "Block storage volumes for use with EC2 instances."),
    ("Glacier", "Storage", 5_000_000, 200, 0.004, 99.9, 10, 86, ["S3"],
     ["Archival Storage", "Compliance", "Backup"],
     "Low-cost archival storage optimized for infrequent access."),
    ("FSx", "Storage", 10_000_000, 300, 0.12, 99.95, 12, 89, [],
     ["Enterprise Applications", "File Sharing", "Data Analytics"],
     "Managed file storage built on popular enterprise file systems."),
    ("EFS", "Storage", 12_000_000, 500, 0.08, 99.99, 14, 90, ["EC2"],
     ["Content Management", "Web Development", "Big Data Analytics"],
     "Elastic, scalable NFS file system for cloud applications."),
    ("StorageGateway", "Storage", 8_000_000, 350, 0.07, 99.9, 12, 85, ["S3"],
     ["Hybrid Cloud", "Backup", "Business Continuity"],
     "Hybrid cloud storage service integrating on-premises with AWS."),
    ("Backup", "Storage", 6_000_000, 300, 0.03, 99.9, 12, 83, ["S3", "EBS"],
     ["Disaster Recovery", "Compliance", "Data Retention"],
     "Centralized backup service for AWS resources and on-premises data."),

    # --- Database ---
    ("RDS", "Database", 5_000_000, 300, 0.2, 99.95, 14, 90, [],
     ["Business Applications", "Transactional Systems", "Web Applications", "E-commerce"],
     "Managed relational database service supporting multiple engines."),
    ("DynamoDB", "Database", 30_000_000, 600, 0.01, 99.99, 16, 91, [],
     ["Mobile Apps", "Gaming", "IoT", "Real-time Applications"],
     "Fully managed NoSQL database for fast and flexible performance."),
    ("Aurora", "Database", 8_000_000, 400, 0.15, 99.99, 16, 92, [],
     ["E-commerce", "Business Applications", "SaaS"],
     "High-performance relational database compatible with MySQL and PostgreSQL."),
    ("Redshift", "Database", 6_000_000, 350, 0.25, 99.9, 12, 89, [],
     ["Data Warehousing", "Business Intelligence", "Analytics"],
     "Fast data warehouse for big data analytics at scale."),
    ("DocumentDB", "Database", 4_000_000, 250, 0.18, 99.95, 12, 87, [],
     ["Content Management", "Social Networks", "Web Applications"],
     "Managed document database compatible with MongoDB."),
    ("Neptune", "Database", 3_000_000, 200, 0.16, 99.9, 10, 86, [],
     ["Knowledge Graphs", "Recommendation Systems", "Fraud Detection"],
     "Managed graph database service for relationships and graph queries."),
    ("ElastiCache", "Database", 7_000_000, 500, 0.12, 99.95, 14, 88, [],
     ["Real-time Applications", "Gaming", "Social Media", "Caching"],
     "In-memory caching service compatible with Redis and Memcached."),

    # --- AI / ML ---
    ("SageMaker", "AI", 2_000_000, 200, 0.5, 99.9, 10, 87, [],
     ["Machine Learning", "Automation", "Prediction Systems", "Business Intelligence"],
     "Managed service to build, train, and deploy machine learning models."),
    ("Rekognition", "AI", 3_000_000, 250, 0.003, 99.9, 12, 85, [],
     ["Security", "Social Media", "Automation", "Retail"],
     "Image and video analysis for object, face, and activity recognition."),
    ("Comprehend", "AI", 1_500_000, 180, 0.004, 99.9, 12, 84, [],
     ["Natural Language Processing", "Business Intelligence", "Sentiment Analysis"],
     "Natural language processing service for text insights and sentiment."),
    ("Translate", "AI", 1_800_000, 220, 0.006, 99.9, 12, 83, [],
     ["Global Applications", "E-commerce", "Education"],
     "Neural machine translation service for multiple languages."),
    ("Lex", "AI", 2_200_000, 250, 0.007, 99.9, 12, 82, [],
     ["Chatbots", "Customer Service", "Automation"],
     "Conversational interface service with voice and text."),
    ("Polly", "AI", 2_000_000, 200, 0.005, 99.9, 12, 83, [],
     ["Accessibility", "Education", "Gaming", "IoT"],
     "Text-to-speech service with lifelike voices."),
    ("Textract", "AI", 2_500_000, 210, 0.008, 99.9, 12, 84, [],
     ["Business Automation", "Financial Services", "Healthcare"],
     "Extracts text and data from scanned documents using ML."),
]



for name, s_type, throughput, concurrency, cost, uptime, points, security, deps, technologies, description in services:
    uri = '_'.join(name.lower().split())
    service_uri = URIRef(N[uri])

    g.add((service_uri, RDF.type, N[s_type + "Service"]))
    g.add((service_uri, FOAF.name, Literal(name)))
    g.add((service_uri, DC.description, Literal(description)))
    g.add((service_uri, N.service_type, Literal(s_type)))

    # Metrics
    g.add((service_uri, N.has_throughput, Literal(throughput, datatype=XSD.float)))
    g.add((service_uri, N.has_concurrency, Literal(concurrency, datatype=XSD.integer)))
    g.add((service_uri, N.has_unitary_cost, Literal(cost, datatype=XSD.float)))
    g.add((service_uri, N.has_uptime, Literal(uptime, datatype=XSD.float)))
    g.add((service_uri, N.has_presence_points, Literal(points, datatype=XSD.integer)))
    g.add((service_uri, N.has_security_rating, Literal(security, datatype=XSD.float)))

    # Dependencies
    for dep in deps:
        g.add((service_uri, N.requires, URIRef(N[dep])))

    # Supported technologies
    for tech in technologies:
        uri = '_'.join(tech.lower().split())
        tech_ref = URIRef(N[uri])
        g.add((service_uri, N.supports_technology, tech_ref))
        g.add((tech_ref, FOAF.name, Literal(tech)))

    # Description
    g.add((service_uri, N.description, Literal(description)))

support_services = (
    # (Service, Description, Throughput, Concurrency, Cost, Uptime, PresencePoints, Security, Enhances, Compromises)

    ("CloudWatch", "Monitoring and observability with metrics and alerts.",
     20000.0, 600, 2.5, 99.5, 8, 70.0,
     ["Scalability", "Cost"], ["Security"]),

    ("CloudTrail", "Logging and auditing API activity across AWS accounts.",
     8000.0, 200, 5.0, 98.5, 6, 90.0,
     ["Security", "Cost"], ["Scalability"]),

    ("AWS Shield", "DDoS protection service for higher resiliency.",
     50000.0, 900, 8.0, 99.99, 14, 95.0,
     ["Availability", "Security"], ["Cost"]),

    ("KMS", "Encryption key management to secure applications and data.",
     6000.0, 150, 7.5, 99.8, 5, 99.0,
     ["Security"], ["Cost", "Scalability"]),

    ("Systems Manager", "Operational insights and automation for AWS resources.",
     30000.0, 750, 3.0, 97.0, 9, 65.0,
     ["Scalability", "Cost"], ["Security"]),

    ("AWS Backup", "Centralized backup service for AWS workloads.",
     12000.0, 400, 6.5, 99.9, 10, 85.0,
     ["Availability", "Security"], ["Cost"]),

    ("ELB", "Load balancer distributing traffic across instances.",
     70000.0, 1000, 6.0, 99.99, 15, 80.0,
     ["Availability", "Scalability"], ["Cost", "Security"]),

    ("Auto Scaling", "Adjusts compute resources based on workload demand.",
     90000.0, 950, 2.0, 99.8, 12, 70.0,
     ["Scalability", "Cost"], ["Security"]),
)
# Add Support Services to RDF Graph
for (name, description, throughput, concurrency, cost, uptime, points, security, enhances, compromises) in support_services:
    uri = '_'.join(name.lower().split())
    service_uri = URIRef(N[uri])
    g.add((service_uri, RDF.type, N.SupportService))
    g.add((service_uri, FOAF.name, Literal(name)))
    g.add((service_uri, DC.description, Literal(description)))
    g.add((service_uri, N.service_type, Literal('Support')))


    # Metrics
    g.add((service_uri, N.has_throughput, Literal(throughput, datatype=XSD.float)))
    g.add((service_uri, N.has_concurrency, Literal(concurrency, datatype=XSD.integer)))
    g.add((service_uri, N.has_unitary_cost, Literal(cost, datatype=XSD.float)))
    g.add((service_uri, N.has_uptime, Literal(uptime, datatype=XSD.float)))
    g.add((service_uri, N.has_presence_points, Literal(points, datatype=XSD.integer)))
    g.add((service_uri, N.has_security_rating, Literal(security, datatype=XSD.float)))

    # Enhances priorities
    for enh in enhances:
        g.add((service_uri, N.enhancesPriority, N[enh]))

    # Compromises priorities
    for comp in compromises:
        g.add((service_uri, N.compromisesPriority, N[comp]))

# Compatibilidades entre servicios
service_compatibility = [
    [1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1],
    [0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0],
    [0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1],
    [0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0],
    [1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1],
    [1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0],
    [1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1],
    [0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0],
    [0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0],
    [0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1],
    [0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1],
    [1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1],
    [0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1],
    [0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0],
    [1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1],
    [0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1],
    [0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0],
    [1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0]]

for i, row in enumerate(service_compatibility):
    for j, compatible in enumerate(row):
        uri1 = '_'.join(services[i][0].lower().split())
        uri2 = '_'.join(services[j][0].lower().split())
        s1 = URIRef(N[uri1])
        s2 = URIRef(N[uri2])
        if compatible:
            g.add((s1, N.compatible_with, s2))



# LÓGICA DIFUSA

from owlrl import DeductiveClosure, RDFS_Semantics
DeductiveClosure(RDFS_Semantics, axiomatic_triples=True, datatype_axioms=False).expand(g)
print(g.serialize(format="turtle"))

import numpy as np
import math
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Encontrar mínimos y máximos para normalizar la escalabilidad
min_log_throughput = math.log10(min(s[2] for s in services))
max_log_throughput = math.log10(max(s[2] for s in services))
min_concurrency = min(s[3] for s in services)
max_concurrency = max(s[3] for s in services)

def evaluar_servicio_difuso(cost, security, availability, scalability):
    evaluador_difuso.input['costo_in'] = cost
    evaluador_difuso.input['seguridad_in'] = security
    evaluador_difuso.input['disponibilidad_in'] = availability
    evaluador_difuso.input['escalabilidad_in'] = scalability
    evaluador_difuso.compute()
    resultados = {}
    salidas_numericas = {'Cost': evaluador_difuso.output.get('eval_costo', 50), 'Security': evaluador_difuso.output.get('eval_seguridad', 50), 'Availability': evaluador_difuso.output.get('eval_disponibilidad', 50), 'Scalability': evaluador_difuso.output.get('eval_escalabilidad', 50)}
    for metrica, puntaje in salidas_numericas.items():
        etiqueta = ''
        if puntaje <= 40:
            etiqueta = 'bajo'
        elif puntaje <= 70:
            etiqueta = 'medio'
        else:
            etiqueta = 'alto'
        resultados[metrica] = {'etiqueta': etiqueta, 'puntaje': round(puntaje, 2)}
    return resultados
    

def procesar_servicios_para_logica_difusa(throughput, concurrency, cost, uptime, points, security):

    # Normalizar throughput (escala 0-500)
    norm_throughput = 500 * (math.log10(throughput) - min_log_throughput) / (max_log_throughput - min_log_throughput)
    # Normalizar concurrency (escala 0-500)
    norm_concurrency = 500 * (concurrency - min_concurrency) / (max_concurrency - min_concurrency)

    return evaluar_servicio_difuso(
        cost=cost,
        security=max(0, security - (points * 0.25)),
        availability=min(100, uptime + (points * 0.005)),
        scalability=norm_throughput + norm_concurrency
    )



# --- Lógica Difusa ---
costo_in = ctrl.Antecedent(np.arange(0, 11, 0.1), 'costo_in')
seguridad_in = ctrl.Antecedent(np.arange(0, 101, 1), 'seguridad_in')
disponibilidad_in = ctrl.Antecedent(np.arange(95, 100.01, 0.01), 'disponibilidad_in')
escalabilidad_in = ctrl.Antecedent(np.arange(0, 1001, 1), 'escalabilidad_in')
eval_costo = ctrl.Consequent(np.arange(0, 101, 1), 'eval_costo')
eval_seguridad = ctrl.Consequent(np.arange(0, 101, 1), 'eval_seguridad')
eval_disponibilidad = ctrl.Consequent(np.arange(0, 101, 1), 'eval_disponibilidad')
eval_escalabilidad = ctrl.Consequent(np.arange(0, 101, 1), 'eval_escalabilidad')

costo_in['bajo'] = fuzz.trapmf(costo_in.universe, [0, 0, 2, 4])
costo_in['medio'] = fuzz.trimf(costo_in.universe, [2, 5, 8])
costo_in['alto'] = fuzz.gaussmf(costo_in.universe, 10, 1.5)
costo_in['muy_alto'] = costo_in['alto'].mf ** 2
seguridad_in['baja'] = fuzz.trimf(seguridad_in.universe, [0, 0, 80])
seguridad_in['adecuada'] = fuzz.trapmf(seguridad_in.universe, [70, 80, 90, 95])
seguridad_in['robusta'] = fuzz.trimf(seguridad_in.universe, [85, 100, 100])
seguridad_in['ligeramente_robusta'] = seguridad_in['robusta'].mf ** 0.5
disponibilidad_in['baja'] = fuzz.trimf(disponibilidad_in.universe, [95, 95, 99.9])
disponibilidad_in['estandar'] = fuzz.trimf(disponibilidad_in.universe, [99.0, 99.95, 99.99])
disponibilidad_in['alta'] = fuzz.trimf(disponibilidad_in.universe, [99.95, 100, 100])
escalabilidad_in['baja'] = fuzz.trimf(escalabilidad_in.universe, [0, 0, 300])
escalabilidad_in['moderada'] = fuzz.trimf(escalabilidad_in.universe, [200, 500, 800])
escalabilidad_in['alta'] = fuzz.trimf(escalabilidad_in.universe, [700, 1000, 1000])
for output in [eval_costo, eval_seguridad, eval_disponibilidad, eval_escalabilidad]:
    output['bajo'] = fuzz.trimf(output.universe, [0, 0, 50])
    output['medio'] = fuzz.trimf(output.universe, [0, 50, 100])
    output['alto'] = fuzz.trimf(output.universe, [50, 100, 100])

regla1 = ctrl.Rule(costo_in['bajo'], eval_costo['bajo'])
regla2 = ctrl.Rule(costo_in['medio'], eval_costo['medio'])
regla3 = ctrl.Rule(costo_in['alto'], eval_costo['alto'])
regla4 = ctrl.Rule(seguridad_in['robusta'] & disponibilidad_in['alta'], eval_seguridad['alto'])
regla5 = ctrl.Rule(seguridad_in['baja'] | disponibilidad_in['baja'], eval_seguridad['bajo'])
regla6 = ctrl.Rule(escalabilidad_in['alta'], eval_escalabilidad['alto'])
regla7 = ctrl.Rule(escalabilidad_in['baja'], eval_escalabilidad['bajo'])
regla8 = ctrl.Rule(disponibilidad_in['alta'], eval_disponibilidad['alto'])
regla9 = ctrl.Rule(costo_in['alto'], eval_costo['alto'])
regla10 = ctrl.Rule(seguridad_in['adecuada'], eval_seguridad['medio'])
regla11 = ctrl.Rule(costo_in['muy_alto'], eval_costo['alto'])
regla12 = ctrl.Rule(seguridad_in['ligeramente_robusta'], eval_seguridad['medio'])
regla13 = ctrl.Rule(~seguridad_in['robusta'], eval_seguridad['medio'])

sistema_ctrl = ctrl.ControlSystem([regla1, regla2, regla3, regla4, regla5, regla6, regla7, regla8, regla9, regla10, regla11, regla12, regla13])
evaluador_difuso = ctrl.ControlSystemSimulation(sistema_ctrl)

print("Módulo de Lógica Difusa configurado y listo.")







# Parche temporal para evitar fallos en el import
import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import *
#####################################
# Definición de clases de ontología #
#####################################

# Tecnologías.
class Technology(Fact):
    pass

# Un servicio cloud específico (ej. EC2, S3, RDS).
class Service(Fact):
    pass

# Métrica de un servicio (ej. uptime=99.99).
class PriorityMetric(Fact):
    pass

# Expresa que un servicio depende de otro.
class Requires(Fact):
    pass

# Expresa que un servicio es compatible con otro.
class Supports(Fact):
    pass

# Expresa que un servicio soporta una tecnología.
class SupportsTechnology(Fact):
    pass

# Expresa que un servicio de soporte influye positiva o negativamente en una métrica.
class Affection(Fact):
    pass

# Expresa que un servicio tiene una métrica con un valor específico.
class HasMetricAtValue(Fact):
    pass

##########################
# Decisiones del usuario #
##########################

# Tecnología con la que se quiere conectar
class EdgeService(Fact):
    pass

class UsesServiceType(Fact):
    pass

# Tecnología seleccionada
class UsesTechnology(Fact):
    pass

# Prioridad que quiere tener el usuario en su sistema.
class UsesPriority(Fact):  
    pass

# Relación entre servicios ya aceptada
class UsesConnect(Fact):
    pass

# Usuario usará un servicio
class UsesService(Fact):
    pass

class ApplicationScreen(Fact):
    pass

def local_name(node):
    """Extrae la parte después de '#' o el último segmento tras '/'. si node no es URIRef devuelve su str()."""
    s = str(node)
    if isinstance(node, URIRef):
        if '#' in s:
            return s.split('#')[-1]
        return s.rstrip('/').split('/')[-1]
    return s


def translate_graph_to_facts(g):
    from rdflib.namespace import FOAF, DC
    global N

    # Helper para obtener literal Python
    def lit_val(node):
        if isinstance(node, Literal):
            try:
                return node.toPython()
            except Exception:
                return str(node)
        return str(node)

    out = {
        "technologies": [],
        "services": [],
        "priority_metrics": [],
        "requires": [],
        "supports": [],
        "supports_technology": [],
        "affections": [],
        "metrics": [],
    }

    # ---------- Priority metrics ----------
    for s, _, o in g.triples((None, N.has_objective, None)):
        out["priority_metrics"].append(
            PriorityMetric(name=local_name(s), objective=lit_val(o))
        )

    # ---------- Technologies ----------
    for s, _, o in g.triples((None, N.supports_technology, None)):
        s_name, o_name = local_name(s), local_name(o)
        for ps, _, t in g.triples((None, FOAF.name, None)):
            if ps == s:
                s_name = lit_val(t)
            if ps == o:
                o_name = lit_val(t)
        out["supports_technology"].append(SupportsTechnology(service=s_name, technology=o_name))

    for t, _, _ in g.triples((None, RDF.type, N.Technology)):
        name = local_name(t)
        for _, _, o in g.triples((t, FOAF.name, None)):
            name = lit_val(o)
            break
        out["technologies"].append(Technology(name=name))


    # ---------- Services ----------

    for s, _, _ in g.triples((None, RDF.type, N.Service)):
        # nombre
        name = None
        for _, _, o in g.triples((s, FOAF.name, None)):
            name = lit_val(o)
            break
        if not name:
            name = local_name(s)


        # tipo de servicio
        st = None
        for _, _, o in g.triples((s, N.service_type, None)):
            st = lit_val(o)
            break
        
        if st is None:
            continue

        # métricas
        def get_val(pred_name):
            for _, _, o in g.triples((s, N[pred_name], None)):
                    return lit_val(o)
            return None

        throughput = get_val("has_throughput")
        concurrency = get_val("has_concurrency")
        unitary_cost = get_val("has_unitary_cost")
        uptime = get_val("has_uptime")
        presence_points = get_val("has_presence_points")
        security = get_val("has_security_rating")

        
        if st == "Support":
            for _, _, o in g.triples((s, N["enhancesPriority"], None)):
                out['affections'].append(Affection(service=name, priority=local_name(o), type='enhances'))
            for _, _, o in g.triples((s, N["compromisesPriority"], None)):
                out['affections'].append(Affection(service=name, priority=local_name(o), type='compromises'))
        # descripción
        desc = None
        for _, _, o in g.triples((s, DC.description, None)):
            desc = lit_val(o)
            break

        # dependencias
        deps = []
        for _, _, o in g.triples((s, N["requires"], None)):
            deps.append(local_name(o))


        # tecnologías soportadas
        techs = []
        for _, _, t in g.triples((s, N["supports_technology"], None)):
            tname = None
            for _, _, o in g.triples((t, FOAF.name, None)):
                tname = lit_val(o)
                break
            if not tname:
                tname = local_name(t)
            techs.append(tname)
        
        
        # Metrics
        defuzzed_metrics = procesar_servicios_para_logica_difusa(throughput, concurrency, unitary_cost, uptime, presence_points, security)
        for metric, value in defuzzed_metrics.items():
            out["metrics"].append(HasMetricAtValue(service=name, metric=metric, value=value['puntaje'], label=value['etiqueta']))

        svc = Service(
            name=name, service_type=st, description=desc,
            throughput=throughput, concurrency=concurrency, unitary_cost=unitary_cost,
            uptime=uptime, presence_points=presence_points, security=security
        )
        
        out["services"].append(svc)

        for tname in techs:
            out["supports_technology"].append(
                SupportsTechnology(service=local_name(s), technology=tname)
            )

    # ---------- Requires ----------
    
    for s, _, o in g.triples((None, N["requires"], None)):
        s_name, o_name = local_name(s), local_name(o)
        for ps, _, t in g.triples((None, FOAF.name, None)):
            if ps == s:
                s_name = lit_val(t)
            if ps == o:
                o_name = lit_val(t)
        out["requires"].append(Requires(subj=s_name, obj=o_name))

    # ---------- Supports / compatibility ----------
    
    for s, _, o in g.triples((None, N["compatible_with"], None)):
        s_name, o_name = local_name(s), local_name(o)
        for ps, _, t in g.triples((None, FOAF.name, None)):
            if ps == s:
                s_name = lit_val(t)
            if ps == o:
                o_name = lit_val(t)
        out["supports"].append(Supports(subj=s_name, obj=o_name))
        out["supports"].append(Supports(subj=o_name, obj=s_name))

    return out


# ------------- Ejemplo de uso -------------
# Assuming 'g' es tu rdflib.Graph ya poblado (como en tu código), ejecuta:
# facts = translate_graph_to_facts(g)
# print("Technologies:", facts["technologies"])
# print("First 5 services:", facts["services"][:5])

facts_dict = translate_graph_to_facts(g)
for fact in facts_dict:
    print(facts_dict[fact])
    
def select_input(options, value, description):
    for i, opt in enumerate(options):
        print(f"{i+1}. {opt}")
    choice = int(input(f"Seleccione {description}: "))
    return options[choice-1] 

import ipywidgets as widgets
from IPython.display import display
import uuid

SALIENCES = {
    "DECISION": 0,
    "I/O": 1,
    "PROCESS": 2,
    "QUERY": 3,
}

# Clase principal que contiene las reglas del sistema experto
class CloudAdvisorApp(KnowledgeEngine):

    def __init__(self, g):
        super().__init__()
        self.g = g
        self.reset_variables()

    def reset_variables(self):
        self.available_service_types = set()
        self.avaiable_used_services = set()
        self.available_priorities = set()
        self.available_technologies = set()
        self.available_services = set()
        self.best_service = (None, -1, None)
        self.support_services = set()
        for fact in list(self.facts.values()):
            if isinstance(fact, [UsesPriority, UsesTechnology, UsesServiceType, EdgeService]):
                self.retract(fact)


    def remove_screens(self):
        for fact in list(self.facts.values()):
            if isinstance(fact, ApplicationScreen):
                self.retract(fact)

    @DefFacts()
    def _initial_facts(self):
        g = self.g
        yield ApplicationScreen('start')
        
        # priority metrics
        for pm in facts_dict.get('priority_metrics', []):
            yield pm

        # technologies
        for tech in facts_dict.get('technologies', []):
            yield tech

        # services (emitimos Service con campos relevantes)
        for svc in facts_dict.get('services', []):
            yield svc

        # requires
        for r in facts_dict.get('requires', []):
            yield r

        # supports / compatible_with
        for s in facts_dict.get('supports', []):
            yield s

        for s in facts_dict.get('supports_technology', []):
            yield s

        for s in facts_dict.get('affections', []):
            yield s

        for s in facts_dict.get('metrics', []):
            yield s



    # Definición de reglas (Mínimo 15) - 3 Niveles de Salience - 2 Casos de control de ejecución - 
    # 1 mecanismo para evitar conflictos entre reglas o bucles infinitos"""
    
    # Pantalla inicial
    @Rule(ApplicationScreen('start'), salience=SALIENCES['I/O'])
    def show_start_screen(self):
        self.reset_variables()
        
        print(' ####### Bienvenido a CloudAdvisorApp #######')
        options = {
            'Agregar servicio a arquitectura': 'choose-connection-edge',
            'Finalizar y generar CloudFormation': 'generate-cloudformation'
        }
        keys = list(options.keys())
        print('Que desea hacer?')
        selection = select_input(
            options=[opt for opt in keys],
            value=keys[0],
            description='Opción',
        )
        print(f'Seleccionaste: {options[selection]}\n\n')

        self.remove_screens()
        self.declare(ApplicationScreen(options[selection]))


    # Pantalla para elegir el tipo de servicio que se desea relacionar
    @Rule(
        ApplicationScreen('choose-connection-edge')
        & UsesService(name=MATCH.name, id=MATCH.id)
        & NOT(UsesService(name=MATCH.name, id=MATCH.id, service_type='Support')), salience=SALIENCES['QUERY'])
    def get_used_services(self, name, id):
        self.avaiable_used_services.add((name, id))

    @Rule(ApplicationScreen('choose-connection-edge'), salience=SALIENCES['I/O'])
    def show_connection_edge_screen(self):
        print('Elija el servicio que desea relacionar:')
        options = [('Crear nuevo servicio', None)] + [ (f'{name} ({id})', (name, id)) for name, id in self.avaiable_used_services]
        options = dict(options)
        keys = list(options.keys())

        selection = select_input(
            options=keys,
            value=keys[0],
            description='Servicio',
        )
        print(f'Seleccionaste: {selection}\n\n')

        if options[selection] is not None:
            name, id = options[selection]
            print("Declarado edge")
            self.declare(EdgeService(name=name, id=id))
        self.remove_screens()
        self.declare(ApplicationScreen('choose-service-type'))





    # Regla para pasar por todos los servicios disponibles y registrar su service type para mostrarlo en el select input
    @Rule(
        ApplicationScreen('choose-service-type')
        & (NOT(EdgeService(name=MATCH.aux)) | Supports(subj=MATCH.aux, obj=MATCH.service))
        & Service(name=MATCH.service, service_type=MATCH.stype), salience=SALIENCES['QUERY'])
    def get_service_types(self, stype):
        if stype != 'Support':
            self.available_service_types.add(stype)

    # Regla para mostrar el select después de haber registrado los service types disponibles
    @Rule(ApplicationScreen('choose-service-type'), salience=SALIENCES['I/O'])
    def show_service_type_select(self):
        service_types = list(self.available_service_types)

        if len(service_types) == 0:
            print('No hay servicios compatibles.\n')
            for fact in self.facts.values():
                if isinstance(fact, ApplicationScreen):
                    self.retract(fact)
            self.remove_screens()
            self.declare(ApplicationScreen('start'))
            return

        print('Elija el tipo de servicio que desea:')
        selection = select_input(
            options=service_types,
            value=service_types[0],
            description='Tipo de Servicio',
        )
        print(f'Seleccionaste: {selection}\n\n')
        self.remove_screens()
        self.declare(ApplicationScreen('choose-technology'))
        self.declare(UsesServiceType(service_type=selection))


    
    @Rule(
    ApplicationScreen('choose-technology')
    & ((NOT(EdgeService(name=MATCH.aux)) | Supports(subj=MATCH.aux, obj=MATCH.service)))
    & UsesServiceType(service_type=MATCH.service_type)
    & Service(name=MATCH.service, service_type=MATCH.service_type)
    & SupportsTechnology(service=MATCH.service, technology=MATCH.technology), salience=SALIENCES['QUERY'])
    def get_technologies_noedge(self, technology):
        self.available_technologies.add(technology)

    # Regla para mostrar el select después de haber registrado las tecnologías disponibles
    @Rule(ApplicationScreen('choose-technology'), salience=SALIENCES['I/O'])
    def show_technology_select(self):
        technologies = list(self.available_technologies)
        print('Elija la tecnología que desea:')
        selection = select_input(
            options=technologies,
            value=technologies[0],
            description='Tecnología',
        )
        print(f'Seleccionaste: {selection}\n\n')
        self.declare(UsesTechnology(technology=selection))
        self.remove_screens()
        self.declare(ApplicationScreen('choose-priority'))
    

    # Seleccionar la metrica prioritaria
    @Rule(
        ApplicationScreen('choose-priority')
        & PriorityMetric(name=MATCH.name, objective=MATCH.objective), salience=SALIENCES['QUERY'])
    def get_priorities(self, name, objective):
        self.available_priorities.add((name, objective))
    
    # Regla para mostrar el select después de haber registrado las prioridades disponibles
    @Rule(ApplicationScreen('choose-priority'), salience=SALIENCES['I/O'])
    def show_priority_select(self):
        priorities = dict([(f'{name} ({objective})', (name, objective)) for name, objective in self.available_priorities])
        keys = list(priorities.keys())
        
        print('Elija la prioridad que desea:')
        selection = select_input(
            options=keys,
            value=keys[0],
            description='Prioridad',
        )
        print(f'Seleccionaste: {selection}\n\n')
        name, objective = priorities[selection]
        self.declare(UsesPriority(name=name, objective=objective))
        self.remove_screens()
        self.declare(ApplicationScreen('choose-service'))

    # Seleccionar la servicio
    @Rule(
        ApplicationScreen('choose-service')
        & (NOT(EdgeService(name=MATCH.aux)) | Supports(subj=MATCH.aux, obj=MATCH.name))
        & Service(name=MATCH.name, service_type=MATCH.service_type)
        & SupportsTechnology(service=MATCH.name, technology=MATCH.technology)
        & UsesServiceType(service_type=MATCH.service_type)
        & UsesTechnology(technology=MATCH.technology)
        & PriorityMetric(name=MATCH.priority, objective=MATCH.objective)
        & UsesPriority(name=MATCH.priority)
        & HasMetricAtValue(service=MATCH.name, metric=MATCH.priority, value=MATCH.value, label=MATCH.label), salience=SALIENCES['QUERY'])
    def get_best_service(self, name, value, label, objective):
        multiplier = 1 if objective == 'maximize' else -1
        best_service, best_metric_value, best_label = self.best_service
        if best_service is None or value * multiplier > best_metric_value * multiplier:
            self.best_service = (name, value, label)
        


    # Regla para decidir el servicio con mejor métrica
    @Rule(
        ApplicationScreen('choose-service')
        & UsesPriority(name=MATCH.priority)
        & EdgeService(name=MATCH.edge), salience=SALIENCES['PROCESS'])
    def service_select(self, priority, edge):
        name, value, label = self.best_service
        print(f'Se ha seleccionado el servicio {name} con  {priority}={value}% ({label})')
        self.declare(UsesService(name=name, id=uuid.uuid4()))
        self.declare(UsesConnect(subj=name, obj=edge))
        self.remove_screens()
        self.declare(ApplicationScreen('choose-support-service'))

    @Rule(
        ApplicationScreen('choose-service')
        & UsesPriority(name=MATCH.priority)
        & NOT(EdgeService(name=MATCH.edge)), salience=SALIENCES['PROCESS'])
    def service_select_noedge(self, priority):
        name, value, label = self.best_service
        print(f'Se ha seleccionado el servicio {name} con  {priority}={value}% ({label})')
        self.declare(UsesService(name=name, id=uuid.uuid4()))
        self.remove_screens()
        self.declare(ApplicationScreen('choose-support-service'))

    @Rule(
        ApplicationScreen('choose-support-service')
        & Service(name=MATCH.name, service_type='Support')
        & UsesPriority(name=MATCH.priority)
        & PriorityMetric(name=MATCH.priority, objective=MATCH.objective)
        & HasMetricAtValue(service=MATCH.name, metric=MATCH.priority, value=MATCH.value, label=MATCH.label)
        & Affection(service=MATCH.name, priority=MATCH.priority, type='enhances'), salience=SALIENCES['QUERY'])
    def get_support_services(self, name, value, label, objective):
        current_name, current_value, current_label = self.best_service
        pct_change = 100 * (value - current_value) / current_value 
        multiplier = 1 if objective == 'maximize' else -1
        better_worse = 'mejora' if pct_change * multiplier > 0 else 'compromete'
        self.available_services.add((name, pct_change, better_worse))

    @Rule(ApplicationScreen('choose-support-service'), salience=SALIENCES['I/O'])
    def choose_support_service(self):
        services = list(self.available_services)
        options = [('No agregar servicio de soporte', None)] + \
        [ (f'{name} ({pct_change:.2f}% - {better_worse})', (name, pct_change, better_worse)) for name, pct_change, better_worse in services if better_worse == 'mejora']
        if len(services) == 1:
            print('No hay servicios de soporte que mejoren tu experiencia.\n')
            self.remove_screens()
            self.declare(ApplicationScreen('start'))
            return
        print('Elija el servicio de soporte que desea:')
        
        options = dict(options)
        keys = list(options.keys())
        selection = select_input(
            options=keys,
            value=keys[0],
            description='Servicio de soporte',
        )
        print(f'Seleccionaste: {selection}\n\n')
        if options[selection] is not None:
            name, pct_change, better_worse = options[selection]
            self.declare(UsesService(name=name, id=uuid.uuid4()))
            self.declare(UsesConnect(subj=name, obj=self.best_service[0]))
        self.remove_screens()
        self.declare(ApplicationScreen('start'))


app = CloudAdvisorApp(g)
app.reset()
app.run()
