from collections import namedtuple as nt

Ingredient = nt('Ingredient', ['name', 'capacity', 'durability', 'flavor', 'texture', 'calories'])

def parse_ingredient(line: str) -> Ingredient:
    tokens = line.strip().split()
    return Ingredient(tokens[0].rstrip(':'),
                      int(tokens[2].rstrip(',')),
                      int(tokens[4].rstrip(',')),
                      int(tokens[6].rstrip(',')),
                      int(tokens[8].rstrip(',')),
                      int(tokens[10]))

ingredients = [parse_ingredient(line.strip()) for line in open('input.txt').readlines()]

def score(recipe: {Ingredient: int}, calorie_count: int = None) -> int:
    if calorie_count is not None:
        calories = sum(amt * ingredient.calories for ingredient, amt in recipe.items())
        if calories != calorie_count:
            return 0
    capacity = max(0, sum(amt * ingredient.capacity for ingredient, amt in recipe.items()))
    durability = max(0, sum(amt * ingredient.durability for ingredient, amt in recipe.items()))
    flavor = max(0, sum(amt * ingredient.flavor for ingredient, amt in recipe.items()))
    texture = max(0, sum(amt * ingredient.texture for ingredient, amt in recipe.items()))
    return capacity * durability * flavor * texture

def generate_recipes(total: int, calorie_count: int):
    part1 = 0
    part2 = 0
    for i in range(total + 1):
        for j in range(total + 1 - i):
            for k in range(total + 1 - i - j):
                for l in range(total + 1 - i - j - k):
                    if i + j + k + l == total:
                        recipe = {ingredients[0]: i, ingredients[1]: j, ingredients[2]: k, ingredients[3]: l}
                        part1 = max(part1, score(recipe))
                        part2 = max(part2, score(recipe, calorie_count))
    print(part1)
    print(part2)
                            
generate_recipes(100, 500)
