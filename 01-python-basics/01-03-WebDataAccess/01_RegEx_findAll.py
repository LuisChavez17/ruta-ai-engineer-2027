import re

fname = input("Enter file name: ")
if len(fname) < 1:
    fname = "regex_sum_42.txt"

fh = open(fname)
ttl = 0

for line in fh:
    nums = re.findall('[0-9]+', line)
    
    for num in nums:
        ttl = ttl + int(num)

print("Total sum:", ttl)

# nums = re.findall('[0-9]+', line) is a regular expression that finds all sequences of digits (0-9) in the given line. The '+' indicates that it will match one or more occurrences of the preceding element (in this case, digits).   

#why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
# 1. **Data Extraction**: AI agents can use this code to extract numerical data from text files, which can be useful for various applications such as data analysis, reporting, and decision-making.
# 2. **Pattern Recognition**: The use of regular expressions allows AI agents to recognize patterns in text data, enabling them to identify and extract relevant information efficiently.
# 3. **Automation**: AI agents can automate the process of summing numbers from text files, reducing the need for manual data entry and processing, which can save time and resources.
# 4. **Data Cleaning**: This code can help AI agents clean and preprocess data  by extracting only the relevant numerical information, which can be important for machine learning and data analysis tasks.
# 5. **Integration with Other Systems**: The extracted numerical data can be integrated with                
# other systems or databases for further analysis, reporting, or visualization, allowing AI agents to provide more comprehensive insights.
# 6. **Real-time Processing**: AI agents can use this code to process text data in real-time, extracting and summing numbers as they are received, which can be useful for monitoring and alerting systems.         
# 7. **Feature Engineering**: The extracted numerical values can be used as features in machine learning models, allowing AI agents to improve their predictive capabilities based on the numerical data present in text files.     
# 8. **Error Detection**: By analyzing the extracted numbers, AI agents can identify anomalies or errors in the data, which can help in maintaining data quality and integrity.         

