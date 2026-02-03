c_MODEL_EMBEDDING_NAME = "sentence-transformers/all-MiniLM-L6-v2"
c_MODEL_LLM_NAME = "google/gemma-3-1b" # change this model name
c_API = "http://127.0.0.1:1234/v1" # use LMStudio or OpenAI key and change for you

# prise en compte des échanges précédents pour réaliser la requetes
c_RANKING = 5
c_SIMILARITY = "similarity"
c_CHUNK_SIZE = 1000
c_CHUNK_OVERLAP = 200
c_POMPT = "À partir de la conversation ci-dessus, génère une requête de recherche à effectuer et qui permet de répondre de manière précise à demande de l'utilisateur"