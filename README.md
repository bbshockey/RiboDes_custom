# RiboDes_custom

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![BioPython](https://img.shields.io/badge/BioPython-1.79+-green.svg)](https://biopython.org/)

**RiboDes_custom** is an automated ribozyme design tool that generates optimized ribozyme designs for targeting specific RNA sequences. Built for researchers working with RNA therapeutics, gene regulation, and synthetic biology.

## 🚀 Features

- **Automated Ribozyme Design**: Generate ribozyme designs targeting specific RNA sequences
- **Multi-species Support**: Optimized for Bacteria, Eukaryota, and Archaea
- **Parallel Processing**: Multi-core CPU utilization for faster computation
- **Smart Sequence Analysis**: Automatic reference and target sequence handling
- **Visualization**: Generate graphs showing guide scores and variable regions
- **Flexible Parameters**: Configurable guide lengths, IGS lengths, and scoring methods

## 📋 Prerequisites

- Python 3.7 or higher
- Required Python packages (see `requirements.txt`)
- FASTA files containing target RNA sequences

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/RiboDes_custom.git
   cd RiboDes_custom
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

### Basic Usage

```bash
python Main_BjornRiboDesign.py -p /path/to/base/folder gene_name
```

### Parameters

- `-p, --path`: Base folder path containing gene folders
- `gene_name`: Name of the gene folder to process

### Example

```bash
python Main_BjornRiboDesign.py -p /Users/bjornshockey/Desktop/RiboDes_Usable dnaK
```

### Input File Structure

Your base folder should contain gene folders with the following structure:
```
base_folder/
├── gene_name/
│   ├── gene_name.filt.fasta    # Test sequences
│   └── ... (other files)
```

The tool will automatically create:
- `gene_name_target.filt.fasta` (copy of test sequences)
- `gene_name_reference.fasta` (first sequence as reference)

## 📊 Output

The tool generates comprehensive output in `RiboDesignerOutputFolder_{gene_name}/`:

- **CSV Files**: Detailed ribozyme designs with scores and metrics
- **Visualizations**: PNG graphs showing guide scores and variable regions
- **Pickle Files**: Serialized data for further analysis
- **Aligned Amplicons**: Processed sequence alignments

### Key Output Files

- `Ribodesigner_Output_Modified.csv`: Main results with optimized designs
- `test_sequences_{gene_name}_guide_scores.png`: Guide RNA scoring visualization
- `test_sequences_{gene_name}_var_regs.png`: Variable regions analysis

## ⚙️ Configuration

### Default Parameters

- **Guide Length**: 50 nucleotides
- **IGS Length**: 5 nucleotides (pentanucleotide)
- **Scoring**: Weighted scoring system
- **Variable Regions**: Optimized for bacterial sequences
- **Workers**: Uses all available CPU cores

### Customizing Parameters

Modify the parameters in `Main_BjornRiboDesign.py`:

```python
# Guide RNA parameters
m = 5      # IGS/pentanucleotide length
n = 50     # Ideal guide length
minlen = n # Minimum tolerated guide length

# Variable regions for different organisms
var_regs_dict = {
    'All': e_coli_var_regs,        # Bacteria
    'Bacteria': e_coli_var_regs,   # E. coli optimized
    'Eukaryota': s_cerevisiae_var_regs,  # S. cerevisiae optimized
    'Archaea': m_smithii_var_regs  # M. smithii optimized
}
```

## 🔬 How It Works

1. **Input Processing**: Reads FASTA files and sets up reference/target sequences
2. **Sequence Analysis**: Identifies variable regions and conserved sequences
3. **Guide Design**: Generates optimal guide RNA sequences
4. **Scoring**: Calculates targeting efficiency and specificity scores
5. **Optimization**: Uses parallel processing to evaluate multiple designs
6. **Output Generation**: Creates comprehensive results and visualizations

## 📁 Project Structure

```
RiboDes_custom/
├── Main_BjornRiboDesign.py      # Main execution script
├── ribodesigner.py              # Core ribozyme design engine
├── requirements.txt             # Python dependencies
├── README.md                   # This file
├── LICENSE                     # MIT License
├── .gitignore                 # Git ignore patterns
└── examples/                   # Example data and usage
```

## 🧪 Example Use Cases

- **RNA Therapeutics**: Design ribozymes for gene silencing
- **Gene Regulation**: Create tools for controlling gene expression
- **Synthetic Biology**: Engineer RNA-based circuits and sensors
- **Research**: Study RNA structure-function relationships

## 🤝 Contributing

We welcome contributions! Please feel free to submit issues, feature requests, or pull requests.

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and commit: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built on the foundation of ribozyme design principles
- Utilizes BioPython for sequence analysis
- Multi-processing capabilities for performance optimization

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/RiboDes_custom/issues) page
2. Create a new issue with detailed information
3. Include your Python version, OS, and error messages

## 🔄 Version History

- **v1.0.0**: Initial release with core ribozyme design functionality
- **v1.1.0**: Added multi-species support and improved visualization
- **v1.2.0**: Enhanced parallel processing and parameter optimization

---

**Made with ❤️ for the RNA research community** 