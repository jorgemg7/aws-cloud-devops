# 🚀 AWS Cloud DevOps Project — FastAPI en ECS con RDS

## 📌 Descripción

Este proyecto demuestra el despliegue completo de una aplicación **FastAPI** en AWS utilizando una arquitectura moderna basada en contenedores.

Incluye:

* Backend en FastAPI
* Contenedores Docker
* Orquestación con ECS Fargate
* Base de datos PostgreSQL en RDS
* Balanceo de carga con Application Load Balancer (ALB)
* Gestión segura de credenciales con Secrets Manager

---

## 🏗️ Arquitectura

El flujo de la aplicación es el siguiente:

```
Usuario → ALB → ECS (Fargate) → RDS
                    ↓
             Secrets Manager
```

---

## ⚙️ Tecnologías utilizadas

* Docker
* FastAPI
* AWS ECS (Fargate)
* AWS RDS (PostgreSQL)
* AWS ECR
* AWS Application Load Balancer
* AWS Secrets Manager
* AWS CloudWatch

---

## 📦 Registro de imagen en ECR

Repositorio donde se almacena la imagen Docker de la aplicación:

![ECR](docs/ecr.png)

---

## 🚀 Servicio en ECS

Servicio desplegado en ECS ejecutando la aplicación en Fargate:

![ECS](docs/ecs-service.png)

---

## ⚖️ Balanceador de carga (ALB)

El Application Load Balancer distribuye el tráfico hacia los contenedores:

![ALB](docs/alb.png)

---

## 🗄️ Base de datos (RDS)

Instancia de PostgreSQL gestionada en AWS RDS:

![RDS](docs/rds.png)

---

## 🔐 Gestión de secretos

Uso de Secrets Manager para almacenar la variable `DATABASE_URL` de forma segura:

![Secrets Manager](docs/secrets-manager.png)

---

## 🔒 Seguridad (Security Groups)

Configuración de reglas de entrada/salida para permitir la comunicación entre servicios:

![Security Groups](docs/security-groups.png)

---

## 📊 Logs y monitorización

Logs de la aplicación enviados a CloudWatch para debugging:

![CloudWatch](docs/logs-cloudwatch.png)

---

## 🌐 Aplicación en funcionamiento

Aplicación accesible públicamente a través del ALB:

![App](docs/app-running.png)

Documentación automática de FastAPI:

![FastAPI Docs](docs/fastapi-docs.png)

---

## 🚀 Despliegue

### 1. Construcción de la imagen

```bash
docker build -t fastapi-app .
```

### 2. Push a ECR

```bash
docker tag fastapi-app <ECR_URI>
docker push <ECR_URI>
```

### 3. Configuración en ECS

* Crear Task Definition
* Configurar variables de entorno con Secrets Manager
* Crear Service en Fargate
* Asociar Application Load Balancer

---

## 🔐 Seguridad

* Uso de Secrets Manager para credenciales
* Uso de Security Groups para control de red
* Exclusión de archivos sensibles (`.pem`, `.env`) mediante `.gitignore`

---

## 🐛 Problemas encontrados y soluciones

### ❌ Error: conexión a la base de datos

* Causa: `DATABASE_URL` incorrecto
* Solución: configuración correcta en Secrets Manager

---

### ❌ Error: tareas reiniciándose continuamente en ECS

* Causa: fallo en la conexión inicial a la base de datos
* Solución: implementación de retry en la conexión

---

### ❌ Error: health checks fallando

* Causa: endpoint incorrecto
* Solución: uso de `/docs` como endpoint de health check

---

### ❌ Error: hostname RDS no resolvible

* Causa: endpoint incorrecto (`endpoint-rds`)
* Solución: uso del endpoint real de RDS

---

## 📈 Mejoras futuras

* CI/CD con GitHub Actions
* HTTPS con AWS Certificate Manager
* Dominio personalizado
* Auto scaling avanzado
* Observabilidad con Prometheus/Grafana

---

## 👨‍💻 Autor

Jorge
