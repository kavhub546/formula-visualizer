from renderers.algebra_renderer import render_algebra

with open("current_formula.txt", "r") as f:
    formula = f.read().strip()

render_algebra(formula)

print("Slides generated")