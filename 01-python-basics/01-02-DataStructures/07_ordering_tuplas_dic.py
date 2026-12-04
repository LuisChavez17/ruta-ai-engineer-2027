name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

hour_counts = dict()

for line in handle:
    if not line.startswith("From "):
        continue
    words = line.split()
    time_str = words[5]          # Ejemplo: '09:14:16'
    time_parts = time_str.split(":")
    hour = time_parts[0]         # Ejemplo: '09'
    hour_counts[hour] = hour_counts.get(hour, 0) + 1

for hour, count in sorted(hour_counts.items()):
    print(hour, count)

#time_str = words[5] makes a string with the time, then we split it by ":" to get the hour part. We use a dictionary to count occurrences of each hour and finally print the counts sorted by hour.
#time_parts = time_str.split(":") splits the time string into a list of parts, where the first part (index 0) is the hour. We then use this hour as a key in the dictionary to count how many times each hour appears in the email timestamps. The final loop sorts the dictionary items by hour and prints them in order.  
#hour = time_parts[0]  # This line extracts the hour from the time string, which is the first element of the list created by splitting the time string at the colon.
#hour_counts[hour] = hour_counts.get(hour, 0) + 1  # This line updates the count of emails for the extracted hour in the dictionary. If the hour is not already a key in the dictionary, it initializes it to 0 and then increments it by 1.
#for hour, count in sorted(hour_counts.items()):  # This loop iterates over the items in the hour_counts dictionary, sorted by hour. It prints each hour and its corresponding count of emails.

#why does use this code on AI Agents?
# This code can be useful for AI agents in several ways:
# 1. **Data Analysis**: AI agents can use this code to analyze email data and identify patterns in email activity based on the time of day. This can help in understanding user behavior, peak activity hours, and trends in communication.
# 2. **Feature Extraction**: The code demonstrates how to extract features (in this case, the hour of email activity) from text data, which can be used as input for machine learning models or other AI applications. This can be particularly useful for time-based analysis or predictive modeling.     
# 3. **Pattern Recognition**: By counting occurrences of emails sent at different hours, AI agents can learn to recognize patterns in communication data, which can be valuable for tasks like email classification, anomaly detection, or scheduling optimization.
# 4. **Visualization**: The output of this code can be used to create visualizations (like histograms or line charts) that show email activity over time, which can help AI agents in presenting insights and making data-driven decisions.
# 5. **Anomaly Detection**: By analyzing the distribution of email activity across different hours, AI agents can identify unusual patterns or spikes in activity that may indicate potential issues, such as spam attacks or system malfunctions.
# 6. **Resource Allocation**: Understanding peak email activity hours can help AI agents in optimizing resource allocation, such as server load balancing or scheduling maintenance during low-activity periods.
# 7. **User Behavior Analysis**: By analyzing the frequency of emails sent at different hours, AI agents can gain insights into user behavior and preferences, which can inform personalized recommendations or targeted marketing strategies.
# 8. **Time Series Analysis**: The hourly counts can be used for time series analysis, allowing AI agents to forecast future email activity based on historical patterns, which can be valuable for planning and decision-making.
# 9. **Integration with Other Data Sources**: The hourly email activity data can be combined with other data sources (like user demographics or geographic information) to provide a more comprehensive analysis of communication patterns and trends.
# 10. **Automation**: AI agents can automate the process of analyzing email activity by running this code on a regular basis, allowing for continuous monitoring and reporting of email trends without manual intervention.
