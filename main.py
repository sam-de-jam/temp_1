
from rich import print
import httpx

def main ():
    resp = httpx.get("https:/icanhazdadjoke.com/",head={"accept": "application/json"})
    data = resp.json()
    print ({"name": data['name'], 'stars': data['stargazers_count']})


if __name__=="__main__":
    main()
