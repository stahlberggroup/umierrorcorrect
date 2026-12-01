#!/bin/bash

config_file=$1
input_dir=$( grep -m1 "input_dir" $config_file | awk '{print $2}' | tr -d '"' )
cores=$( grep -m1 "threads" $config_file | awk '{print $2}' | tr -d '"' )
reference_dir=$( dirname $( grep -m1 "reference_fasta" $config_file | awk '{print $2}' | tr -d '"' ) )
reference_file=$( basename $( grep -m1 "reference_fasta" $config_file | awk '{print $2}' | tr -d '"' ) )
output_prefix=$( grep -m1 "output_prefix" $config_file | awk '{print $2}' | tr -d '"' )
cwd=$( pwd )
output="${cwd}/${output_prefix}"
mkdir -p $output
config_file="${cwd}/${config_file}"
bedfile=$( grep -m1 "bed_file" $config_file | awk '{print $2}' | tr -d '"' )
bedfile="${cwd}/${bedfile}"
bedfilename=$( basename $( grep -m1 "bed_file" $config_file | awk '{print $2}' | tr -d '"' ) )

docker run \
           -v $input_dir:/pipeline/data \
           -v $config_file:/pipeline/config.yaml \
           -v $reference_dir:/pipeline/references \
           -v $output:/pipeline/$output_prefix \
           -v $bedfile:/pipeline/$bedfilename \
           -w /pipeline \
           tobiasosterlund/uec_snakemake \
           --cores $cores \
           "$@"
echo $input_dir
echo $cores
echo $reference_dir
echo $reference_file
echo $output_prefix
echo $output
echo $bedfile
echo $bedfilename
