fname = input("Enter file name: ")
fh = open(fname)

for line in fh:
    line_clean = line.rstrip()
    print(line_clean.upper())

#why does use this code on AI Agents?       
#This code can be useful for AI agents in several ways:
#1. **Text Normalization**: AI agents can use this code to normalize text data by converting it to uppercase, which can be important for tasks such as text classification, sentiment analysis, or named entity recognition where case sensitivity may affect the results.
#2. **Data Cleaning**: The code demonstrates basic text cleaning techniques, such as removing   trailing whitespace using `.rstrip()`. AI agents can leverage these techniques to preprocess text data before feeding it into machine learning models, ensuring that the data is clean and consistent.          
#Why do we use .rstrip()? Each line within a .txt file already ends with an invisible line break character (\n),
#  and the print() function adds another line break at the end. If you don't use .rstrip(),
#  the text will be printed with empty lines in the middle