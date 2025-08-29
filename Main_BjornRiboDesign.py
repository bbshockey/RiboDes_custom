import multiprocessing as mp
import sys
import shutil
import os
import argparse
from Bio import SeqIO

import ribodesigner
from ribodesigner import (
    import_data_to_df,
    run_local,
    run_remote,
    ribodesigner_routine,
    extract_unique_ids
)

def find_test_fasta(gene_folder, gene_name):
    """Find the test FASTA file in the gene folder."""
    test_fasta_pattern = f"{gene_name}.filt.fasta"
    test_fasta_path = os.path.join(gene_folder, test_fasta_pattern)
    
    if not os.path.exists(test_fasta_path):
        raise FileNotFoundError(f"Test FASTA file not found: {test_fasta_path}")
    
    return test_fasta_path

def create_target_fasta(test_fasta_path, gene_name):
    """Create a copy of the test FASTA as the target FASTA."""
    target_fasta_path = test_fasta_path.replace(".filt.fasta", "_target.filt.fasta")
    
    # Copy the test file to create target file
    shutil.copy(test_fasta_path, target_fasta_path)
    
    return target_fasta_path

def create_reference_fasta(test_fasta_path, gene_name):
    """Create a reference FASTA file with the first sequence from the test file."""
    ref_fasta_path = test_fasta_path.replace(".filt.fasta", "_reference.fasta")
    
    # Read the first sequence from the test file
    with open(test_fasta_path, 'r') as test_file:
        sequences = list(SeqIO.parse(test_file, "fasta"))
        
        if not sequences:
            raise ValueError(f"No sequences found in {test_fasta_path}")
        
        # Take the first sequence as reference
        reference_seq = sequences[0]
        
        # Write reference sequence to new file
        with open(ref_fasta_path, 'w') as ref_file:
            SeqIO.write(reference_seq, ref_file, "fasta")
    
    return ref_fasta_path

def setup_input_files(base_folder, gene_name):
    """Set up all required input files based on folder structure and gene name."""
    # Construct the gene folder path
    gene_folder = os.path.join(base_folder, gene_name)
    
    if not os.path.exists(gene_folder):
        raise FileNotFoundError(f"Gene folder not found: {gene_folder}")
    
    # Find test FASTA file
    test_fasta_path = find_test_fasta(gene_folder, gene_name)
    print(f"Found test FASTA: {test_fasta_path}")
    
    # Create target FASTA (copy of test FASTA)
    target_fasta_path = create_target_fasta(test_fasta_path, gene_name)
    print(f"Created target FASTA: {target_fasta_path}")
    
    # Create reference FASTA (first sequence from test FASTA)
    ref_fasta_path = create_reference_fasta(test_fasta_path, gene_name)
    print(f"Created reference FASTA: {ref_fasta_path}")
    
    return [test_fasta_path], [target_fasta_path], ref_fasta_path

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description='RiboDesigner - Automated ribozyme design tool')
    parser.add_argument('-p', '--path', required=True, 
                       help='Base folder path containing gene folders')
    parser.add_argument('gene_name', 
                       help='Name of the gene folder to process')
    
    args = parser.parse_args()
    
    try:
        # Set up input files
        test_seqs_to_process, target_seqs_to_process, ref_path = setup_input_files(
            args.path, args.gene_name
        )
        
        # Set up output directory
        out_path = os.getcwd()
        output_folder = os.path.join(out_path, f"RiboDesignerOutputFolder_{args.gene_name}")
        os.makedirs(output_folder, exist_ok=True)
        
        # Copy target file to output folder
        shutil.copy(target_seqs_to_process[0], output_folder)
        # Copy reference fasta to output folder
        shutil.copy(ref_path, output_folder)
        
        # Configuration parameters
        m = 5  # IGS/pentanucleotide length
        n = 50  # ideal guide length
        minlen = n  # minimum tolerated guide length
        
        run_remotely = False
        worker_number = 0
        number_of_workers = mp.cpu_count()
        
        # Variable regions definitions
        s_cerevisiae_var_regs = [
            (69, 80), (126, 292), (478, 510), (643, 850),
            (1048, 1070), (1350, 1400), (1480, 1531), (1674, 1730)
        ]
        e_coli_var_regs = [
            (69, 99), (137, 242), (433, 497), (576, 682),
            (822, 879), (986, 1043), (1117, 1173), (1243, 1294),
            (1435, 1465)
        ]
        m_smithii_var_regs = [
            (64, 75), (113, 223), (389, 437), (514, 622),
            (760, 822), (923, 982), (1052, 1119), (1190, 1241),
            (1388, 1413)
        ]
        var_regs_dict = {
            'All': e_coli_var_regs,
            'Bacteria': e_coli_var_regs,
            'Eukaryota': s_cerevisiae_var_regs,
            'Archaea': m_smithii_var_regs
        }
        
        # Extract unique IDs
        unique_ids_list = []
        for tf in target_seqs_to_process:
            uids = extract_unique_ids(tf)
            print(f"Unique IDs for {tf}: {uids}")
            unique_ids_list.append(uids)
        
        # Run design routine
        target_file_names, test_file_names = ribodesigner_routine(
            target_seqs_to_process=target_seqs_to_process,
            test_seqs_to_process=test_seqs_to_process,
            out_path=output_folder,
            ref_seq_file=ref_path,
            guide_len=n,
            igs_len=m,
            min_len=minlen,
            graph_results=True,
            var_regs=var_regs_dict['Bacteria'],
            graph_type='png',
            get_consensus_batches_test=True,
            get_consensus_batches_designs=False,
            batch_num=10,
            score_type='weighted',
            msa_fast=True,
            remove_x_dupes_in_graph=True,
            var_regs_lim=1800,
            min_true_cov=0,
            percent_of_target_seqs_used=1,
            gaps_allowed=False,
            random_guide_sample_size=10,
            flexible_igs=True
        )
        
        if run_remotely:
            run_remote(
                output_folder,
                n,
                n_limit=1,
                scratch_path=os.path.join(output_folder, 'modified'),
                number_of_workers=number_of_workers,
                worker_number=worker_number
            )
        else:
            output, output_files = run_local(
                output_folder=output_folder,
                guide_len=n,
                num_of_workers=number_of_workers
            )
            df_data = import_data_to_df(output_files)
            
            if not df_data.empty:
                df_data['Unique_Ids'] = ', '.join(unique_ids_list)
            else:
                print("Warning: DataFrame is empty. Skipping adding Unique_Ids.")
            
            desired_columns = [
                'id', 'igs', 'reference_idx', 'guide', 'full_guide_g_igs',
                'num_of_targets', 'score_type', 'score', 'U_IGS_coverage',
                'U_IGS_on target', 'true_U_IGS_cov', 'composite_score',
                'target_Domain'
            ]
            df_data = df_data[desired_columns]
            df_data.to_csv(
                os.path.join(output_folder, "Ribodesigner_Output_Modified.csv"),
                index=False
            )
        
        print('RiboDesigner finished successfully!')
        print(f'Output saved to: {os.path.join(output_folder, "Ribodesigner_Output_Modified.csv")}')
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
