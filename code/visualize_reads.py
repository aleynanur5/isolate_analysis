import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os

input_csv = sys.argv[1]     # Snakefile'dan gelen 1. argüman (girdi CSV)
output_png = sys.argv[2]    # Snakefile'dan gelen 2. argüman (çıktı PNG)

# Klasör yoksa oluştur
output_dir = os.path.dirname(output_png)
os.makedirs(output_dir, exist_ok=True)

# Sample ismini yakala
sample_prefix = os.path.basename(output_png).replace('_GCp_Histogram.png', '')

df = pd.read_csv(input_csv)
df_reads = df[df['Read_ID'] != 'ALL']

sns.set_theme(style="whitegrid")

# 1. GC Content (Snakemake'in takip ettiği ana grafik)
plt.figure(figsize=(8, 5))
sns.histplot(df_reads['GC%'], kde=True, color='teal')
plt.title(f'{sample_prefix} - GC Content Distribution')
plt.xlabel('GC %')
plt.savefig(output_png, dpi=300)
plt.close()

# 2. Read Length
plt.figure(figsize=(8, 5))
sns.histplot(df_reads['Length'], kde=True, color='coral')
plt.title(f'{sample_prefix} - Read Length Distribution')
plt.xlabel('Length (bp)')
plt.savefig(os.path.join(output_dir, f'{sample_prefix}_Length_Histogram.png'), dpi=300)
plt.close()

# 3. Mean Quality
plt.figure(figsize=(8, 5))
sns.histplot(df_reads['Mean_Quality'], kde=True, color='purple')
plt.title(f'{sample_prefix} - Mean Phred Quality Score Distribution')
plt.xlabel('Quality Score')
plt.savefig(os.path.join(output_dir, f'{sample_prefix}_Mean_Quality_Histogram.png'), dpi=300)
plt.close()

print(f"✅ Plots saved successfully to {output_dir}")
