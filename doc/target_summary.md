## Documentation for "target summary"

UMIErrorCorrect creates a summary with target coverage (number of consensus reads per target).

### Input files

- bed file (target coordinates)

The bed file is a tab separated file with at least 4 fields (chromosome, start, stop, name) describing the targets. The bed file should have no header.

Example: 

`targets.bed`
```
chr3       178916888       178916995       PIK3CA_1
chr3       178952016       178952140       PIK3CA_2
chr4       55599271        55599392        KIT_1
chr17      7576995 7577196 TP53_7
chr17      7577448 7577649 TP53_1
```

- positions file (optional)
The positions file is a list of hot spot positions. If included, the number of reads at each position,together with the total coverage at that position will be listed in the output files. The positions file should contain a header and six fields, chromosome, start, stop, name, reference variant and alternative variant.

Example: 

`positions.txt`
```
chromosome      start   end     name    reference       alternative
chr17   7673802 7673802 TP53_p.R273H    C       T
chr17   7674220 7674220 TP53_p.R248Q    C       T
chr17   7674240 7674240 TP53_c.723delC  G       D
chr3    179234297       179234297       PIK3CA_p.H1047R A       G
chr4    54733155        54733155        KIT_p.D816V     A       T
```

### Output files

Among the other files produced by UmiErrorCorrect these two files are created, describing the coverage and number of variants at position of interest.

```
Sample_coverage_per_target.tsv
Sample__variants_per_target.tsv
````

If no positions file is provided only the first of these two files will be created.