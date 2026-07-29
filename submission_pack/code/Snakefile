SAMPLES = ["unknown_isolate"]

rule all:
    input:
        expand("results/qc/{sample}_NanoPlot-report.html", sample=SAMPLES),
        expand("results/qc/{sample}_NanoStats.txt", sample=SAMPLES),
        expand("results/metrics/{sample}_read_metrics.csv", sample=SAMPLES),
        expand("results/visualization/{sample}_GCp_Histogram.png", sample=SAMPLES),
        expand("results/assembly/{sample}/assembly.fasta", sample=SAMPLES)

rule nanoplot:
    input:
        "data/{sample}.fastq.gz"
    output:
        html="results/qc/{sample}_NanoPlot-report.html",
        stats="results/qc/{sample}_NanoStats.txt",
        detail_dir=directory("results/qc/{sample}_details")
    log:
        "logs/{sample}_nanoplot.log"
    shell:
        """
        mkdir -p {output.detail_dir}
        NanoPlot -t 2 --fastq {input} -o {output.detail_dir} --plots kde dot > {log} 2>&1
        mv {output.detail_dir}/NanoPlot-report.html {output.html}
        mv {output.detail_dir}/NanoStats.txt {output.stats}
        """

rule calculate_metrics:
    input:
        "data/{sample}.fastq.gz"
    output:
        "results/metrics/{sample}_read_metrics.csv"
    shell:
        "python code/calculate_metrics.py {input} {output}"

rule visualize_reads:
    input:
        "results/metrics/{sample}_read_metrics.csv"
    output:
        "results/visualization/{sample}_GCp_Histogram.png"
    shell:
        "python code/visualize_reads.py {input} {output}"

rule raven_assembly:
    input:
        "data/{sample}_filtered.fastq.gz"
    output:
        fasta="results/assembly/{sample}/assembly.fasta"
    params:
        out_dir="results/assembly/{sample}"
    log:
        "logs/{sample}_raven.log"
    shell:
        """
        mkdir -p {params.out_dir}
        raven -t 2 {input} > {output.fasta} 2> {log}
        """
