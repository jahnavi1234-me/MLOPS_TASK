# clean_csv.py
input_file = "data.csv"
output_file = "data_fixed.csv"

with open(input_file, "r", encoding="utf-8") as f_in, open(output_file, "w", encoding="utf-8") as f_out:
    for line in f_in:
        # Remove starting and ending quotes and any extra spaces/newlines
        cleaned_line = line.strip().strip('"')
        f_out.write(cleaned_line + "\n")

print(f"Cleaned CSV saved to {output_file}")