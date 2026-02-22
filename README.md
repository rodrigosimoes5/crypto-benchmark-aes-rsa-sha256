# Performance Benchmarking of Cryptographic Mechanisms

## Overview

This project evaluates the performance of different cryptographic operations, including AES encryption/decryption, RSA encryption/decryption, and SHA-256 hashing. The benchmark measures execution times for various file sizes and visualizes the results with interactive graphs.

The benchmark provides meaningful performance insights by including:

* Execution time statistics (mean, variance, and standard deviation);

* Visual comparisons between algorithms (e.g., AES vs RSA, AES vs SHA-256);

* Interactive HTML graphs with error bars for more accurate analysis;

* Additional fixed-size file testing to compare performance consistency;

* Automated generation of summary reports and easy navigation via an HTML index page.

## Project Structure

* generate_random_files.py → Generates binary files of predefined sizes.

* aes_benchmark.py → Implements AES-256 encryption and decryption in CTR mode.

* rsa_benchmark.py → Implements RSA encryption and decryption.

* sha256_benchmark.py → Computes SHA-256 hashes.

* gerar.py →  The main script that generates random files, performs the benchmarks, measures execution times and saves the results in CSV files.

* plot_graphs.py → Reads CSV benchmark data, computes statistical metrics (mean, variance, standard deviation), and generates interactive graphs with error bars.

* generate_html.py →  Builds an updated HTML index page linking to the generated performance graphs and adds a "Back to Home" button on each graph page.

* main.py → Orchestrates the entire process by running all necessary scripts.

* plot_fixed_size.py → Generates benchmarking graphs for AES with fixed-size files.

* fixed_file_aes.py → Performs performance benchmarks for AES using fixed-size files of 32KB.

## How to Run

### Prerequisites

Ensure you have Python installed along with the required dependencies:

```bash
pip install cryptography pandas plotly
```
`cryptography` (for AES, SHA-256, and RSA implementations)

`pandas` (for data manipulation and CSV handling)

`plotly` (for generating interactive plots)

### Running the Benchmark ###

To execute the full benchmark process, simply run:

```bash
python main.py
```

This will:

1. Generate random files.

2. Run AES, RSA, and SHA-256 benchmarks.

3. Save execution times in CSV files.

4. Generate interactive performance graphs.

5. Create an HTML report and open it in your browser.


To generate two additional AES performance graphs:

Run
```bash
python fixed_file_aes.py
```
Then run
```bash
python plot_fixed_size.py
```



## Results

#### CSV Benchmark Files:

* aes_benchmark_results.csv

* rsa_benchmark_results.csv

* sha256_benchmark_results.csv

* aes_fixed_size_benchmark.csv


#### Interactive HTML Graphs (with standard deviation as error bars):

* aes_enc_dec_with_error.html — AES Encryption & Decryption Times

* sha256_time_with_error.html — SHA-256 Hash Generation Time

* rsa_enc_dec_with_error.html — RSA Encryption & Decryption Times

* aes_vs_rsa_enc_with_error.html — AES vs RSA Encryption Times

* aes_vs_sha_with_error.html — AES vs SHA-256 Hashing Times

#### Index Page:

* index.html — Interactive homepage with links to all HTML graphs.

#### Additional Graphs (PNG Format):

* aes_32kb_distinct_files.png
This graph illustrates AES performance over 10 runs using 10 distinct 32KB files.

* aes_32kb_fixed_file.png
This graph shows AES performance over 10 runs using the same 32KB file.

## Conclusion

This project provides a detailed performance comparison of AES, SHA-256, and RSA cryptographic algorithms. By running the benchmark, you can analyze how these algorithms perform across different file sizes, helping to make informed decisions when choosing cryptographic algorithms for specific use cases. This makes it a valuable tool for analyzing the computational cost and efficiency of widely used cryptographic algorithms, especially when selecting the most suitable one for real-world applications involving data confidentiality or integrity.



## License

This project is open-source and available under the MIT License.

Authors: Francisca Cerqueira, Iara Ferreira, Rodrigo Simões

Date: April 2025

