#!/usr/bin/env python3
import argparse
from umierrorcorrect.version import __version__
import glob
import sys
import pandas as pd
import numpy as np


def parse_args():
    parser = argparse.ArgumentParser(description="UmiErrorCorrect v. {}. \
                                                  Pipeline for analyzing barcoded amplicon \
                                                  sequencing data with Unique molecular \
                                                  identifiers (UMI)".format(__version__))
    parser.add_argument('-o',  '--output_path', dest='output_path', 
                        help='Path to the output directory, required', required=True )
    parser.add_argument('-bed', '--bed-file', dest='bed_file', 
                        help='Path to a BED file defining the targeted regions, \
                              i.e. chromosomal positions. The Bed file is used \
                              for annotation.')
    parser.add_argument('-pos' ,'--position-file', dest='position_file',   
                        help='Path to a tab-delimited position file defining the \
                              targeted positions. The position file is used for annotation.')
    parser.add_argument('-cons', '--cons_file', dest='cons_file', help='Path to cons file')
    parser.add_argument('-s', '--sample_name', dest='sample_name',
                        help='Sample name that will be used as base name for the output files. \
                        If excluded the sample name will be extracted from the cons file.')   
    parser.add_argument('-f','--fsize', dest='fsize', 
                        help='Family size cutoff (consensus cutoff) for variant calling. [default = %(default)s]', 
                        default=3)
    return(parser.parse_args(args=sys.argv[1:]))



def parse_cons_file(filename,fsize=3):
    df=pd.read_csv(filename, sep='\t', encoding='iso-8859-1')
    df_filtered=df[(df['Consensus group size'] == fsize) &
                   (df['Name'].isnull()==False)]
    return(df_filtered)

def parse_position_file(position_file):
    positions=pd.read_csv(position_file, sep="\t")
    print(positions.head())
    print(len(positions.columns))
    if len(positions.columns) == 4:
        positions.columns =  ["chromosome", "start", "end",	"name"]
    elif len(positions.columns) >= 6:
        positions=positions.iloc[:,0:6]
        positions.columns =  ["chromosome", "start", "end",	"name", "Ref", "Alt"]
    else:
        raise ValueError("Position file must have at least 4 columns: \
                         chromosome, start, end, name")
    return(positions)

def get_coverage(df_filtered, bed_file=None):  
    coverage=df_filtered.groupby("Name")['Coverage'].max()
    if bed_file:
        bed=pd.read_csv(bed_file, sep=r"\s+", header=None)
        bed.columns =  ["chromosome", "start", "end",	"name"]
        coverage=bed.merge(coverage, left_on="name", right_on="Name", how='left')
        coverage=coverage[['chromosome','start','end','name','Coverage']]
    return(coverage)

def get_sample_name(cons_name):
    '''Get the sample name as the basename of the input files.'''
    sample_name=cons_name.split('/')[-1]
    sample_name = sample_name.replace('_cons.tsv','')
    return(sample_name)

def get_positions(df_filtered, positions):
    df_positions=pd.merge(positions, df_filtered, left_on=["chromosome","start"], right_on=["Contig","Position"], how='left')
    df_positions=df_positions[(df_positions['Ref']==df_positions['Reference'])]
    #print(df_positions.head())

    
    #df_check=df_positions[df_positions['Alt']!=df_positions['Max Non-ref Allele']]
    #if len(df_check) > 0:
    idx, cols=pd.factorize(df_positions['Alt'])
    #print(idx, cols)
    counts=df_positions.reindex(cols, axis=1).to_numpy()[np.arange(len(idx)), idx]
    print(len(df_positions))
    print(counts)

    df_positions=df_positions[['chromosome','start','end','name', 'Name','Ref','Alt','Sample Name','Max Non-ref Allele Count','Coverage','Max Non-ref Allele Frequency']]
    df_positions.insert(6, 'Alt Count', counts)
    new_freq=counts/df_positions['Coverage']
    df_positions.insert(9, 'New Alt Frequency', new_freq)
    return(df_positions)

def write_coverage_file(coverage,output_path, sample_name):
    coverage_file=output_path+'/'+sample_name+'_coverage_per_target.tsv'
    coverage.to_csv(coverage_file, sep='\t', index=True)

def write_positions_output(df_positions, output_path, sample_name):
    positions_file=output_path+'/'+sample_name+'_variants_per_target.tsv'
    df_positions.to_csv(positions_file, sep='\t', index=False)

def get_summary_per_target(args):
    #if not args.bed_file and not args.position_file:
    #    raise ValueError("Either a BED file or a position file must be provided for annotation.")  
    if not args.cons_file:
        args.cons_file=glob.glob(args.output_path+'/*cons.tsv')[0]
    if not args.sample_name:
        args.sample_name=get_sample_name(args.cons_file)
    if args.bed_file:
        df_filtered=parse_cons_file(args.cons_file,fsize=int(args.fsize))
    #print(df_filtered.head())
        coverage=get_coverage(df_filtered)
        print(coverage)
    if args.position_file:
        positions=parse_position_file(args.position_file)
        df_positions=get_positions(df_filtered, positions)
    if args.bed_file:
        write_coverage_file(coverage, args.output_path, args.sample_name)
    if args.position_file:
        write_positions_output(df_positions, args.output_path, args.sample_name)
    #print(df_positions)
    
main=get_summary_per_target

if __name__ == "__main__":
    args = parse_args()
    main(args)
