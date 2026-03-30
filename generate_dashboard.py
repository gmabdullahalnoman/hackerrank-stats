import gzip, json
import pandas as pd
import matplotlib.pyplot as plt

with gzip.open('gmabdullahalnom1_data.json.gz', 'rt', encoding='utf-8') as f:
    data = json.load(f)

df = pd.DataFrame(data['submissions'])

# Language chart
lang_counts = df['language'].value_counts()
plt.figure(figsize=(6,4))
lang_counts.plot(kind='bar', color='orange')
plt.title("Languages Used in Submissions")
plt.xlabel("Language")
plt.ylabel("Number of Submissions")
plt.savefig('language_chart.png')
plt.close()

# Contest chart
contest_counts = df['contest'].value_counts().head(10)
plt.figure(figsize=(6,4))
contest_counts.plot(kind='barh', color='skyblue')
plt.title(f"Contests by Submission Count ({len(contest_counts)})")
plt.xlabel("Number of Submissions")
plt.gca().invert_yaxis()
plt.savefig('contest_chart.png')
plt.close()

# Create README.md
with open('README.md', 'w') as f:
    f.write("# HackerRank Stats\n\n")
    f.write("## Languages\n\n")
    f.write("![Languages](language_chart.png)\n\n")
    f.write("## Contests\n\n")
    f.write("![Contests](contest_chart.png)\n")
    