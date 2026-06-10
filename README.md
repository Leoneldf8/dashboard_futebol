# ⚽ Premier League 2024–25 — Dashboard Streamlit

Dashboard interativo de análise estatística da Premier League 2024–25, construído com Streamlit e Plotly.

---

## 🗂️ Estrutura do projeto

```
pl_dashboard/
├── app.py              # Aplicação principal
├── dados.xlsx          # Base de dados dos jogadores
├── requirements.txt    # Dependências Python
├── .gitignore
└── README.md
```

---

## 🚀 Instalação e execução local (VS Code)

### 1. Pré-requisitos
- Python 3.10 ou superior instalado ([python.org](https://python.org))
- VS Code com a extensão **Python** (Microsoft)

### 2. Clonar / abrir o projeto
```bash
# Se ainda não tens o projeto:
git clone https://github.com/<teu-username>/pl-dashboard.git
cd pl-dashboard

# Ou simplesmente abre a pasta no VS Code:
# File → Open Folder → seleciona pl_dashboard/
```

### 3. Criar ambiente virtual (recomendado)
No terminal do VS Code (`Ctrl + \``):
```bash
python -m venv .venv

# Ativar no Windows:
.venv\Scripts\activate

# Ativar no macOS/Linux:
source .venv/bin/activate
```

### 4. Instalar dependências
```bash
pip install -r requirements.txt
```

### 5. Correr o dashboard
```bash
streamlit run app.py
```

O browser abre automaticamente em `http://localhost:8501`

---

## 📤 Publicar no GitHub

### Primeira vez
```bash
git init
git add .
git commit -m "feat: dashboard Premier League 2024-25"
git branch -M main
git remote add origin https://github.com/<teu-username>/pl-dashboard.git
git push -u origin main
```

### Actualizações
```bash
git add .
git commit -m "chore: actualização dos dados / novo gráfico"
git push
```

> **Nota:** o ficheiro `dados.xlsx` está incluído no repositório porque é a base de dados estática do projecto. Se o ficheiro fosse confidencial, adicionaria `dados.xlsx` ao `.gitignore` e carregaria-o à parte.

---

## 🌐 Publicar gratuitamente — Streamlit Community Cloud

É a forma mais simples e gratuita de publicar um projecto Streamlit.

### Passos

1. Faz push do projecto para um repositório **público** no GitHub (ver secção acima).
2. Acede a [share.streamlit.io](https://share.streamlit.io) e faz login com a tua conta GitHub.
3. Clica em **"New app"**.
4. Seleciona:
   - **Repository**: `<teu-username>/pl-dashboard`
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. Clica em **"Deploy!"**

Em 1–2 minutos o dashboard fica disponível num URL público do tipo:
`https://<teu-username>-pl-dashboard-app-xxxx.streamlit.app`

### Alternativas de deploy

| Plataforma | Custo | Notas |
|---|---|---|
| **Streamlit Community Cloud** | Gratuito | Mais fácil, 1 GB RAM |
| **Railway** | Gratuito (tier) | Mais controlo, bom para APIs |
| **Render** | Gratuito (tier) | Suporta web services Docker |
| **Hugging Face Spaces** | Gratuito | Suporta Streamlit nativamente |

---

## 📊 Funcionalidades do dashboard

- **Sidebar**: filtros por equipa, posição, minutos jogados e jogador
- **Painel do jogador**: todas as métricas do jogador seleccionado em destaque
- **Visão Geral**: G+A por equipa, distribuição por posição, xG vs Golos, disciplina
- **Ataque**: top marcadores, xG/90 vs Golos/90, precisão de remate
- **Defesa**: desarmes+interceções, duelos aéreos, mapa de calor de toques por zona
- **Passes**: precisão por posição, passes progressivos recebidos, condução progressiva
- **Perfil de Jogador**: todas as métricas, radar chart normalizado, comparação com a mesma posição
- **Coletivo**: pressão defensiva por zona, construção de jogo, fase ofensiva

---

## 🛠️ Stack técnica

- [Streamlit](https://streamlit.io) — framework web
- [Plotly](https://plotly.com/python/) — gráficos interactivos
- [Pandas](https://pandas.pydata.org) — manipulação de dados
- [NumPy](https://numpy.org) — cálculos numéricos