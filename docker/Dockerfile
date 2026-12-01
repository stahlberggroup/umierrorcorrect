################## BASE IMAGE ######################
FROM anaconda/miniconda:latest

################## METADATA ######################
LABEL base.image="miniconda:latest"
LABEL version="1"
LABEL software="umierrorcorrect"
LABEL software.version="0.30"
LABEL about.summary="Umi error correct pipeline"
LABEL about.home="https://github.com/stahlberggroup/umierrorcorrect"
LABEL about.tags="Genomics"


ENV CONDA_PLUGINS_AUTO_ACCEPT_TOS=true
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    pigz \
    bwa
RUN conda create -n umierrorcorrect -c conda-forge -c bioconda python=3.12 pip numpy pandas snakemake -y && \
    conda config --set default_activation_env umierrorcorrect
RUN conda run -n umierrorcorrect python -m pip install umierrorcorrect
RUN conda run -n umierrorcorrect python -m pip install cutadapt
USER root
RUN mkdir -p /pipeline/references && \
    mkdir -p /pipeline/data
WORKDIR /pipeline
COPY Snakefile /pipeline/Snakefile
COPY run_snakemake.sh /pipeline/run_snakemake.sh
RUN chmod +x /pipeline/run_snakemake.sh 
ENTRYPOINT [ "/pipeline/run_snakemake.sh" ]
