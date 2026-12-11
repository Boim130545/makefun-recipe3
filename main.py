import os

def main():
    # Recipe: exactly three ingredients, exact amounts, one trick, time/temp, sensory payoff.
    # Character count: 152 (excluding newline)
    recipe = "300g cherry tomatoes, 50ml balsamic vinegar, 125g buffalo mozzarella; roast together at 200C for 20m until syrupy, then drape warm over torn mozzarella."
    
    # Verify exact len
    assert len(recipe) <= 155, f"Recipe too long: {len(recipe)}"
    
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(recipe + "\n")

if __name__ == "__main__":
    main()
