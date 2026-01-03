# 🤖 Configuration du Chatbot IA (Groq + LLaMA 3.3)

## 🎯 Fonctionnalités

Le chatbot DataSight permet :
- ✅ Questions en langage naturel sur vos données
- ✅ Analyse et comparaisons de zones
- ✅ Insights automatiques
- ✅ Streaming en temps réel (réponses fluides)
- ✅ Historique de conversation
- ✅ 100% GRATUIT (14,400 requêtes/jour)

## 🔑 Étape 1: Obtenir votre clé API Groq (2 minutes)

1. **Allez sur:** https://console.groq.com
2. **Créez un compte** (gratuit, pas de carte bancaire)
3. **Cliquez sur** "Create API Key"
4. **Copiez** votre clé (format: `gsk_...`)

## ⚙️ Étape 2: Configurer dans Streamlit Cloud

### Sur votre dashboard Streamlit (https://share.streamlit.io/):

1. **Ouvrez** votre app "datasight"
2. **Cliquez** sur les 3 points → "Settings"
3. **Allez dans** l'onglet "Secrets"
4. **Ajoutez** cette ligne:

```toml
GROQ_API_KEY = "gsk_votre_vraie_cle_ici"
```

5. **Cliquez** sur "Save"
6. L'app redémarre automatiquement

## ✅ Étape 3: Tester

1. Allez sur: https://datasight.streamlit.app/
2. Connectez-vous (admin / 123)
3. Cliquez sur "💬 Assistant IA"
4. Posez une question: "Combien de points de vente à Casablanca?"
5. 🎉 Ça fonctionne!

## 📊 Exemples de questions

### Questions statistiques
- "Combien de points de vente au total?"
- "Quelle est la zone la plus dense?"
- "Quel est le taux de formalité?"

### Comparaisons
- "Compare Casablanca et Rabat"
- "Quelle ville a le plus de pharmacies?"
- "Différence entre Marrakech et Fès?"

### Analyses
- "Donne-moi des insights sur les données"
- "Quelles sont les tendances principales?"
- "Résume la distribution par catégorie"

## 🔧 Architecture technique

```
┌─────────────────────────────────────────────────────┐
│  UTILISATEUR                                        │
│  "Combien de points à Casablanca?"                 │
└─────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────┐
│  STREAMLIT APP (streamlit_platform.py)              │
│  - Prépare contexte avec données réelles           │
│  - Appelle Groq API                                 │
└─────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────┐
│  GROQ (LLaMA 3.3 70B)                              │
│  - Analyse la question                              │
│  - Génère réponse basée sur contexte               │
│  - Streaming en temps réel                          │
│  - Durée: ~0.5-1 seconde                           │
└─────────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────────┐
│  RÉPONSE AFFICHÉE                                   │
│  "D'après les données, il y a 4,171 points à       │
│   Casablanca-Settat (17.8% du total national)"     │
└─────────────────────────────────────────────────────┘
```

## 💰 Coûts et limites

| Métrique | Limite gratuite | Votre usage estimé |
|----------|-----------------|-------------------|
| **Requêtes/jour** | 14,400 | ~100-200 |
| **Requêtes/minute** | 30 | ~5-10 |
| **Tokens/requête** | Illimité | ~500-1000 |
| **Vitesse** | 500+ tokens/s | Ultra rapide ⚡ |

**Verdict:** Largement suffisant pour un usage normal! 🎉

## 🔒 Sécurité

**Ce qui est envoyé à Groq:**
- ✅ La question de l'utilisateur
- ✅ Statistiques agrégées (totaux, moyennes)
- ❌ PAS les données brutes complètes
- ❌ PAS les coordonnées GPS précises

## 🎓 Arguments académiques (pour le prof)

### Techniques IA utilisées:
1. **Large Language Model (LLM)** - LLaMA 3.3 70B (70 milliards de paramètres)
2. **Architecture Transformer** - Multi-head self-attention
3. **Natural Language Understanding (NLU)** - Compréhension du français
4. **Natural Language Generation (NLG)** - Génération de réponses
5. **Few-Shot Learning** - Adaptation au contexte sans fine-tuning
6. **Prompt Engineering** - Optimisation des instructions système
7. **Streaming Generation** - Génération token par token en temps réel

### Papers de référence:
- "Attention Is All You Need" (Vaswani et al., 2017)
- "Language Models are Few-Shot Learners" (Brown et al., 2020)
- "LLaMA: Open and Efficient Foundation Language Models" (Meta AI, 2023)

### Pourquoi Groq?
- ✅ Infrastructure optimisée (LPU - Language Processing Unit)
- ✅ 10x plus rapide que les GPU traditionnels
- ✅ Gratuit et sans limite pour le développement
- ✅ API compatible avec OpenAI (standard industrie)

## 🚀 Améliorations futures possibles

1. **Ajout d'un module de classification ML** (scikit-learn)
   - Classifier Formel/Informel
   - Prédire la densité des zones

2. **Clustering des zones similaires** (K-Means)
   - Regrouper les zones avec profils similaires
   - Visualisation sur carte

3. **Analyse prédictive** (Regression)
   - Prédire la croissance future
   - Identifier les zones à fort potentiel

4. **RAG (Retrieval-Augmented Generation)**
   - Indexer tous les CSV dans une base vectorielle
   - Réponses encore plus précises

5. **Commandes vocales** (speech-to-text)
   - Poser des questions à la voix
   - Réponses audio

## 🐛 Troubleshooting

### Erreur: "Clé API manquante"
- Vérifiez que vous avez bien ajouté `GROQ_API_KEY` dans les secrets
- Redémarrez l'app après modification des secrets

### Erreur: "Rate limit exceeded"
- Vous avez dépassé 30 requêtes/minute
- Attendez 1 minute ou réessayez

### Le bot ne répond pas
- Vérifiez votre connexion internet
- Consultez les logs Streamlit Cloud

### Les réponses sont incorrectes
- Le bot se base uniquement sur les données fournies
- Lancez un scraping si les données sont vides

## 📞 Support

- **Documentation Groq:** https://console.groq.com/docs
- **Communauté:** https://discord.gg/groq
- **Issues GitHub:** https://github.com/18hyacinthe/Projet-IT/issues

---

**Développé avec ❤️ par DataSight**
