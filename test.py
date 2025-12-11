import redis

r = redis.Redis(
    host="127.0.0.1",
    port=6379,
    db=0,
    decode_responses=True,
)

try:
    
    pong = r.ping()
    print("Redis connecté :", pong)

   
    r.set("test", "Hello Redis!")
    print("Clé 'test' stockée.")

    val = r.get("test")
    print("Valeur de 'test' :", val)

   
    r.set("compteur", 0)
    r.incr("compteur")
    r.incr("compteur")
    print("Compteur après incrément :", r.get("compteur"))

  
    r.hset("user:1", mapping={"prenom": "Fatimazahra", "age": 22})
    user = r.hgetall("user:1")
    print("Hash stocké :", user)

except redis.ConnectionError as e:
    print("Erreur: impossible de se connecter à Redis :", e)
