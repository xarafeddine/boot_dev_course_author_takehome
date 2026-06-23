# Enumerate

When looping over a list, we often need access to the index of each element as well as the element itself. One way to do this is by maintaining a manual counter:

```py
items = ["potion", "shield", "sword"]

i = 0
for item in items:
    print(i, item)
    i += 1

# Prints:
# 0 potion
# 1 shield
# 2 sword
```

Python provides a cleaner, built-in function to handle this situation: `enumerate()`.

`enumerate()` takes an iterable (like a list) and returns an enumerate object, which yields tuples containing the count/index and the value from the iterable.

```py
items = ["potion", "shield", "sword"]

for i, item in enumerate(items):
    print(i, item)

# Prints:
# 0 potion
# 1 shield
# 2 sword
```

We can unpack the index and the item directly in the `for` loop header!

## Start Argument

By default, `enumerate()` starts counting at `0`. However, you can change the starting index by passing a second argument: `start`.

For example, if we want to display a numbered list to our players starting at `1`:

```py
items = ["potion", "shield", "sword"]

for rank, item in enumerate(items, start=1):
    print(f"Rank {rank}: {item}")

# Prints:
# Rank 1: potion
# Rank 2: shield
# Rank 3: sword
```

## Assignment

Complete the `get_leaderboard_positions` function. It takes a list of strings representing player names (`players`) and should return a list of formatted leaderboard position strings:

1. Loop through the list of `players` using the `enumerate()` function.
2. Configure `enumerate()` to start counting from `1` instead of the default `0`.
3. For each player, construct a string formatted as `"{rank}. {player_name}"` (for example, `"1. Arthur"`).
4. Append these formatted strings to a new list and return it.

### Tips

- The `enumerate()` function takes an optional second argument `start` that defaults to `0`. If you pass `start=1`, the counter will start at `1`!
- You can unpack the index/rank and player name directly in your `for` loop:

```py
for rank, player in enumerate(players, start=1):
    # code here
```

- You can use Python f-strings to construct the formatted strings.
