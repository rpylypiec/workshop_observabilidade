# Projeto de Observabilidade com Prometheus e Grafana

## Visão Geral

Este projeto tem como objetivo demonstrar, de forma prática, a implementação de um fluxo de **observabilidade** utilizando métricas customizadas em Python, integradas ao **Prometheus** para coleta e ao **Grafana** para visualização.

A aplicação simula requisições de uma API, gerando métricas relevantes como latência, volume de requisições, erros e conexões ativas, permitindo a construção de dashboards para monitoramento em tempo real.

---

## Arquitetura

A arquitetura do projeto é composta pelos seguintes componentes:

* **Aplicação Python**

  * Responsável por gerar métricas simuladas
  * Expõe endpoint HTTP (`:8080`) para scraping

* **Prometheus**

  * Coleta métricas da aplicação
  * Armazena séries temporais

* **Grafana**

  * Conecta ao Prometheus
  * Permite criação de dashboards interativos

---

## Tecnologias Utilizadas

* Python 3.10.13
* Pyenv (gerenciamento de versão do Python)
* Poetry (gerenciamento de dependências)
* Prometheus
* Grafana
* Docker & Docker Compose

---

## Estrutura do Projeto

```
workshop_observabilidade/
│
├── docker-compose.yml
├── prometheus.yml
├── pyproject.toml
├── poetry.lock
├── main.py
├── prometheus.py
├── README.md
└── src/
    └── prometheus.py
```

---

## Métricas Implementadas

A aplicação utiliza a biblioteca `prometheus_client` para expor as seguintes métricas:

### 🔹 Summary

* `request_processing_seconds`
* Tempo de processamento das requisições

### 🔹 Counter

* `api_request_total`

  * Total de requisições por endpoint, método e status
* `api_errors_total`

  * Total de erros por tipo

### 🔹 Gauge

* `db_active_connections`

  * Número de conexões ativas simuladas

### 🔹 Histogram

* `request_latency_seconds`

  * Distribuição de latência das requisições

---

## Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/rpylypiec/workshop_observabilidade.git
cd workshop_observabilidade
```

---

### 2️⃣ Configurar ambiente Python

```bash
pyenv local 3.10.13
python -m venv .venv
source .venv/bin/activate
```

---

### 3️⃣ Instalar dependências

```bash
pip install poetry
poetry install
```

---

### 4️⃣ Executar aplicação de métricas

```bash
python src/prometheus.py
```

A aplicação ficará disponível em:

```
http://localhost:8080/metrics
```

---

### 5️⃣ Subir Prometheus e Grafana

```bash
docker compose up -d
```

---

## Acessos

* **Prometheus:** http://localhost:9090
* **Grafana:** http://localhost:3000

### Credenciais do Grafana

```
Usuário: admin
Senha: admin
```

---

## Integração no Grafana

1. Acesse o Grafana
2. Configure um **Data Source** do tipo Prometheus:

   ```
   http://prometheus:9090
   ```
3. Crie dashboards utilizando as métricas:

   * `api_request_total`
   * `request_latency_seconds`
   * `api_errors_total`
   * `db_active_connections`

---

## Casos de Uso de Observabilidade

Este projeto permite explorar:

* Monitoramento de latência de APIs
* Análise de taxa de erro
* Volume de requisições
* Simulação de carga
* Criação de dashboards operacionais

---

## Aprendizados

* Instrumentação de aplicações com Prometheus
* Coleta e modelagem de métricas
* Integração entre serviços via Docker
* Construção de dashboards no Grafana
* Boas práticas de observabilidade


