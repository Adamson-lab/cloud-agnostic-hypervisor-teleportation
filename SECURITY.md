# Security Policy: Hypervisor-Breach & Zero-Trust Attestation Model

## Reporting a Vulnerability
Report vulnerabilities privately to **Favour Ikeoluwa Adamson** (`favouradamson803@gmail.com`).

## Threat Assumptions & Cryptographic Guarantees
1. **Malicious Cloud Hypervisor Assumption:** No single cloud provider holds sufficient key material or unsharded state to decrypt customer payloads.
2. **GF(256) Shamir 2-of-3 Threshold:** Master keys and state chunks are split across AWS Nitro, Azure SEV-SNP, and GCP Confidential Space.
3. **Hardware Attestation Gate:** Teleported workloads must present valid TPM/TEE hardware quotes to federated SPIRE before receiving key shares.
