print("Full Multiplication Table (1-10)")

for i in range(1, 11):          # Rows
    for j in range(1, 11):      # Columns
        print(i * j, end="\t")  # \t for table spacing
    print()