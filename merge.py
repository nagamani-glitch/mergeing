import os

folder = '.'  # Current folder
output_file = 'merged.txt'

with open(output_file, 'w', encoding='utf-8') as outfile:
    for filename in os.listdir(folder):
        if filename.endswith('.txt') and filename != output_file:
            with open(filename, 'r', encoding='utf-8') as infile:
                outfile.write(infile.read())
                outfile.write("\n")  # Add a line break between files

print(f"Files merged into {output_file}")