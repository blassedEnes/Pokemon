import random
import aiohttp

class Pokemon:
    Pokemons = {}

    def __init__(self, pokemon_trainer:str):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = random.randint(1, 1000)
        self.name = None
        self.img = None
        self.attack_points = None
        self.defense_points = None
        self.hp = None
    
    async def get_name(self):
         url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
         async with aiohttp.ClientSession() as session:
             async with session.get(url) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data['forms'][0]['name']
                    else:
                         return 'pikachu'
    async def get_img(self):
         url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
         async with aiohttp.ClientSession() as session:
             async with session.get(url) as response:
                    if response.status == 200:
                        data = await response.json()
                        img_url = data['sprites']['front_default']
                        return img_url
                    return None
    async def fetch_stats(self):
        stats = {"attack": 0, "defense" :0, "hp": 0}
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    for stat in data["stats"]:
                        name = stat["stat"]["name"]
                        if name == "attack":
                            stats["attack"] = stat["base_stat"]
                        elif name == "defense":
                            stats["defense"] = stat["base_stat"]
                        elif name == "hp":
                            stats["hp"] = stat["base_stat"]
        return stats
    async def set_stats(self):
        self.name = await self.get_name()
        stats = await self.fetch_stats()
        self.attack_points = stats["attack"]
        self.defense_points = stats["defense"]
        self.hp = stats["hp"]
        self.img = await self.get_img()

        async def info(self):
            return f"pokemonunun ismi {self.name}\nSaldırı:{self.attack_points}\nSavunma:{self.defense_points}\nCan:{self.hp}"