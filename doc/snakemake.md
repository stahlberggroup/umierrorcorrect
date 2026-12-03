## Snakemake documentation

The Snakemake implementation of UMIErrorCorrect requires `Snakemake >= 5.2.0`
The snakefile and config file can be found [here](../docker/)

### Minimal config file

Minimal config file (all other parameters are set to their default value):

`config_minimal.yaml`

```yaml
input_dir: "path/to/input/directory"
output_prefix: "output"
reference_fasta: "/path/hg38/hg38.fa"
bed_file: "../assay_regions.bed"
umi_length: 19
spacer_length: 16
```

### Run the pipeline
Copy the Snakefile and the config file to the run folder and type the following:

    snakemake --cores 8 --configfile config_minimal.yaml

### Complete config file

`config.yaml`

```yaml
###############################################################################################
# REQUIRED # Path to input and output directories, etc
###############################################################################################

input_dir: "/home/xsteto/fastq" # Directory containing input files.
samples_tsv: "samples.tsv" # Path to samples.tsv file (relative to input_dir).
output_prefix: "test2"      # Prefix for output files
reference_fasta: "/home/xsteto/Data/hg38/hg38.fa"
umi_length: 19
spacer_length: 16

###############################################################################################
## OPTIONAL PARAMETERS ##
###############################################################################################
trim_fastq: False # Whether or not to trim fastq files before mapping.
adapter_sequence: "AGATCGGAAGAGC" # Adapter sequence to trim from reads if trim_fastq is True. Default is Illumina adapter sequence.
remove_large_files: False # Whether or not to remove large intermediate files (e.g. fastq, bam, etc) after processing. Default is False.
paired_end: False # Toggle to indicate paired-end reads
bed_file: "../assay_regions.bed" #bed file used for annotation and variant calling
dual: False #True if dual indices are used (UMIs both on R1 and R2)
reverse: False # True if a single index (UMI) is used, but the UMI is located on R2 (reverse read). Default is UMI on R1.
output_json: False # Whether or not to output a JSON file with UMI family information. Default is False.


###############################################################################################
## OPTIONS ##
###############################################################################################

threads: 8                     # Number of processing threads
family_size: 3 #UMI Family size cutoff (consensus cutoff) for variant calling. [default = 3]
variant_calling_method: bbmodel #
edit_distance_threshold: 1 #edit distance threshold for umi clustering
position_threshold: 10 #Position threshold for grouping by position
consensus_method: position
consensus_frequency_threshold: 60.0
indel_frequency_threshold: 60.0
singletons: False
q_value_cutoff: 10
regions_from_bed: False
count_cutoff: 5 # Used if variant calling method is set to "count". Minimum number of reads supporting a variant for it to be called. Default is 5.
params_file: "params.txt" # Path to custom params.txt file (relative to input_dir). 
```

### Samples tsv file

If `samples_tsv`is not in the config it will be created automatically based on the fastq-files in `input_dir`. You can also create your own samples tsv file.

#### Paired end
```
sample  R1      R2
sample1     sample1_R1_001.fastq.gz sample1_R2_001.fastq.gz
sample2     sample2_R1_001.fastq.gz sample2_R2_001.fastq.gz
````

#### Single end (leave the R2 column empty)
```
sample  R1      R2
sample1     sample1_R1_001.fastq.gz 
sample2     sample2_R1_001.fastq.gz 
```
