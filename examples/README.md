# RiboDes_custom Examples

This directory contains examples and sample data to help you get started with RiboDes_custom.

## 📁 Directory Structure

```
examples/
├── README.md                    # This file
├── sample_data/                 # Sample FASTA files
│   ├── 16S/
│   │   ├── 16S.filt.fasta      # Sample 16S rRNA sequences
│   │   └── README.md           # Data description
│   └── dnaK/
│       ├── dnaK.filt.fasta     # Sample dnaK gene sequences
│       └── README.md           # Data description
├── usage_examples/              # Usage examples and scripts
│   ├── basic_usage.py          # Basic usage example
│   ├── custom_parameters.py    # Custom parameter example
│   └── batch_processing.py     # Batch processing example
└── output_examples/             # Sample output files
    ├── sample_output.csv        # Sample CSV output
    └── sample_visualizations/   # Sample PNG files
```

## 🚀 Quick Start Examples

### Example 1: Basic 16S rRNA Analysis

```bash
# Navigate to your project directory
cd /path/to/RiboDes_custom

# Run with sample 16S data
python Main_BjornRiboDesign.py -p examples/sample_data 16S
```

### Example 2: Custom Parameters

```python
# Modify parameters in Main_BjornRiboDesign.py
m = 7          # IGS length (heptanucleotide)
n = 60         # Guide length
minlen = 55    # Minimum guide length

# Use eukaryotic variable regions
var_regs = var_regs_dict['Eukaryota']
```

### Example 3: Batch Processing

```bash
# Process multiple genes
for gene in 16S dnaK rpoB; do
    python Main_BjornRiboDesign.py -p examples/sample_data $gene
done
```

## 📊 Expected Output

After running the tool, you should see:

1. **Console Output**: Progress information and status updates
2. **Output Directory**: `RiboDesignerOutputFolder_{gene_name}/`
3. **Results File**: `Ribodesigner_Output_Modified.csv`
4. **Visualizations**: PNG files showing guide scores and analysis

## 🔧 Troubleshooting

### Common Issues

1. **File Not Found**: Ensure your FASTA files are in the correct location
2. **Memory Issues**: For large datasets, consider reducing batch sizes
3. **Performance**: The tool automatically uses all available CPU cores

### Getting Help

- Check the main [README.md](../README.md)
- Review the [Issues](https://github.com/yourusername/RiboDes_custom/issues) page
- Create a new issue with detailed information

## 📝 Notes

- Sample data is for demonstration purposes only
- Results may vary depending on your system and data
- Always validate results with your specific research requirements 