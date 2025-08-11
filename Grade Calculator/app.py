def calculate_needed_final(q1, q2, q3, q4, midyear, desired_final_grade):
    # Weights
    quarter_weight = 0.225  # 22.5% each
    midyear_weight = 0.05   # 5%
    final_weight = 0.05     # 5%

    # Calculate the weighted sum of the known components
    current_total = (
        q1 * quarter_weight +
        q2 * quarter_weight +
        q3 * quarter_weight +
        q4 * quarter_weight +
        midyear * midyear_weight
    )

    # Calculate the score needed on the final to reach the desired grade
    needed_final = (desired_final_grade - current_total) / final_weight

    # Print result
    if needed_final > 100:
        print(f"You need a {needed_final:.2f}% on the final exam to reach a {desired_final_grade}%. This is not possible.")
    elif needed_final < 60:
        print(f"You only need a {needed_final:.2f}% on the final exam to reach a {desired_final_grade}%. You've already secured it! Just don't fail lol ")
    else:
        print(f"You need a {needed_final:.2f}% on the final exam to reach a {desired_final_grade}% overall. Lock in gang")

# Example usage:
calculate_needed_final(q1=90, q2=94, q3=91, q4=98, midyear=84, desired_final_grade=92
                       )

