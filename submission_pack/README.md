# Bacterial Isolate Analysis Pipeline

This package contains the workflow, computational scripts, and analytical report for the identification, resistance, and virulence profiling of an unknown bacterial isolate using Oxford Nanopore (ONT) long-read sequencing data.

## Requirements

The pipeline relies on a Conda environment (`longread_env`) with the following core tools:
- **Snakemake** (Workflow management)
- **Raven** v1.8.3 (De novo genome assembly)
- **Abricate** v0.7 (AMR, Virulence, and Plasmid screening)
- **mlst** v2.11 (Multilocus sequence typing)
- **NCBI BLAST+** v2.17.0+ (Taxonomic species confirmation)
- **Samtools** v1.19.2 (Quality control and alignment operations)
- **Python 3** (with `pandas`, `matplotlib`, `seaborn`)

## Repository Structure

- `findings.md`: Detailed analytical report, methodology pipeline, resistance/virulence gene profiles, and software/database version tables.
- `code/`: Contains all computational workflows and Python scripts.
  - `code/Snakefile`: Main Snakemake workflow managing the analysis pipeline.
  - `code/calculate_metrics.py`: Python script parsing FASTQ read metrics (read length, Q-scores, coverage).
  - `code/visualize_reads.py`: Python script generating read distribution and quality histograms.

## Running the Pipeline

1. **Activate Environment:**
   ```bash
   conda activate longread_env
   ```

2. **Execute Workflow:**
   To run the entire pipeline via Snakemake:
   ```bash
   snakemake --snakefile code/Snakefile --cores 4
   ```

3. **Output Files:**
   - Assembly results: `results/assembly/`
   - AMR, virulence, and plasmid hits: `results/amr/`, `results/virulence_genes.txt`, and `results/plasmid_genes.txt`
   - MLST results: `results/mlst_result.txt`
   - QC reports and plots: `results/qc/` and `results/visualization/`
