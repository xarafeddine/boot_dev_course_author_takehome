# List Comprehensions

Often, we want to create a new list from an existing list by modifying or filtering its values. For example, if we want to square all the numbers in a list, we might write a loop like this:

```py
numbers = [1, 2, 3, 4, 5]
squares = []
for number in numbers:
    squares.append(number * number)
# squares is now [1, 4, 9, 16, 25]
```

Python has a cleaner, more concise way to do this using a _list comprehension_. A list comprehension allows you to build a new list in a single line of code.

```py
numbers = [1, 2, 3, 4, 5]
squares = [number * number for number in numbers]
# squares is now [1, 4, 9, 16, 25]
```

The general syntax is:

```py
[expression for item in iterable]
```

- `expression` is the operation we want to perform on each item.
- `item` is the variable representing the current element in the loop.
- `iterable` is the original collection (like a list or range).

## Filtering with If

You can also filter elements out of the list by adding an `if` statement to the end of the comprehension. For example, if we only want to square the _even_ numbers in our list:

```py
numbers = [1, 2, 3, 4, 5]
even_squares = [number * number for number in numbers if number % 2 == 0]
# even_squares is now [4, 16]
```

The syntax with a filter looks like:

```py
[expression for item in iterable if condition]
```

## Assignment

Complete the `get_weapon_upgrades` function. It takes a list of weapon levels (`levels`) and should return two new lists:

1. First, use a list comprehension to return a new list containing all levels from `levels`, but with each level increased by `10`.
2. Next, use a list comprehension to return a new list containing only the levels from `levels` that are strictly greater than `5` (do not modify their values).

### Tips

- Remember, you can return multiple values from a function by separating them with commas:

```py
return value1, value2
```

- Do not use a traditional `for` loop; use list comprehensions instead!
