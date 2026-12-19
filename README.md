# Blockchain Concepts

## How to use this repository

The numbered folders inside each section show a recommended learning order. Start at **01** within a section, then continue in ascending order. The nine top-level sections are also numbered to show the broader path.

## Concept Map

<!-- CONCEPT-MAP:START -->

```mermaid
flowchart LR
    root["Blockchain Concepts"]:::root
    n_139a3e9331["01 · Blockchain foundations"]:::section
    n_d1b6fad8b1["What Is a Blockchain?"]:::lesson
    n_57e7aaf770["Distributed Ledger Technology #40;DLT#41;"]:::lesson
    n_870ce74f05["Blockchain Nodes"]:::lesson
    n_7ce17b1f0f["Blockchain Layers"]:::lesson
    n_758d577828["Blockchain Triangle"]:::lesson
    n_fdba59e85e["Smart Contracts"]:::lesson
    n_e2d4ce9268["02 · Cryptography and data structures"]:::section
    n_ddac7bdc36["Hash Functions"]:::lesson
    n_4b1ae04c2f["Keccak-256"]:::lesson
    n_8e75eeef4e["ECDSA"]:::lesson
    n_cfb162cdaa["Merkle Trees"]:::lesson
    n_322bd30771["03 · Ethereum execution"]:::section
    n_e90393a0eb["Ethereum Virtual Machine #40;EVM#41;"]:::lesson
    n_53f4ec5ccb["Ethereum Accounts"]:::lesson
    n_24607070bb["Multisig Contracts"]:::lesson
    n_90d743d1f1["Transactions"]:::lesson
    n_92b7a0e396["Atomic Transactions"]:::lesson
    n_f297a91e6b["EVM Architecture"]:::lesson
    n_50ebb375e8["Bytecode and Opcodes"]:::lesson
    n_21e148e6fe["04 · Ethereum state and data structures"]:::section
    n_3e9c3536e1["Merkle Patricia Trie"]:::lesson
    n_65f088b27b["05 · Consensus and protocol upgrades"]:::section
    n_060f78e090["Consensus Mechanism #40;Proof of Work#41; — PoW"]:::lesson
    n_677a3d75e4["Consensus Mechanism #40;Proof of Stake#41; — PoS"]:::lesson
    n_517cbe0192["Beacon Chain"]:::lesson
    n_d6ac8077e8["Hard Forks and Soft Forks"]:::lesson
    n_1e92fed8c6["EIP-1559"]:::lesson
    n_853ff5bb7f["EIP-4844"]:::lesson
    n_d8e350f883["Blobs"]:::lesson
    n_d188697180["06 · Tokens and standards"]:::section
    n_c47c1c779b["Tokens and Ethereum Standards"]:::lesson
    n_2d5f127390["07 · Scaling"]:::section
    n_b07b166754["Layer 2"]:::lesson
    n_24a4ee3a00["Data Availability"]:::lesson
    n_1391b25f1c["Rollups"]:::lesson
    n_a9ec7222e8["08 · Oracles and interoperability"]:::section
    n_d080f78982["Oracles and Chainlink"]:::lesson
    n_f07aec1190["09 · Decentralized storage and off chain data"]:::section
    n_ad60aadfeb["Decentralized Storage"]:::lesson
    root --> n_139a3e9331
    n_139a3e9331 --> n_d1b6fad8b1
    n_139a3e9331 --> n_57e7aaf770
    n_139a3e9331 --> n_870ce74f05
    n_139a3e9331 --> n_7ce17b1f0f
    n_139a3e9331 --> n_758d577828
    n_139a3e9331 --> n_fdba59e85e
    root --> n_e2d4ce9268
    n_e2d4ce9268 --> n_ddac7bdc36
    n_e2d4ce9268 --> n_4b1ae04c2f
    n_e2d4ce9268 --> n_8e75eeef4e
    n_e2d4ce9268 --> n_cfb162cdaa
    root --> n_322bd30771
    n_322bd30771 --> n_e90393a0eb
    n_322bd30771 --> n_53f4ec5ccb
    n_53f4ec5ccb --> n_24607070bb
    n_322bd30771 --> n_90d743d1f1
    n_90d743d1f1 --> n_92b7a0e396
    n_322bd30771 --> n_f297a91e6b
    n_322bd30771 --> n_50ebb375e8
    root --> n_21e148e6fe
    n_21e148e6fe --> n_3e9c3536e1
    root --> n_65f088b27b
    n_65f088b27b --> n_060f78e090
    n_65f088b27b --> n_677a3d75e4
    n_65f088b27b --> n_517cbe0192
    n_65f088b27b --> n_d6ac8077e8
    n_65f088b27b --> n_1e92fed8c6
    n_65f088b27b --> n_853ff5bb7f
    n_65f088b27b --> n_d8e350f883
    root --> n_d188697180
    n_d188697180 --> n_c47c1c779b
    root --> n_2d5f127390
    n_2d5f127390 --> n_b07b166754
    n_2d5f127390 --> n_24a4ee3a00
    n_2d5f127390 --> n_1391b25f1c
    root --> n_a9ec7222e8
    n_a9ec7222e8 --> n_d080f78982
    root --> n_f07aec1190
    n_f07aec1190 --> n_ad60aadfeb
    click n_d1b6fad8b1 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-blockchain-foundations/01-blockchain/README.md"
    click n_57e7aaf770 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-blockchain-foundations/02-distributed-ledger-technology/README.md"
    click n_870ce74f05 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-blockchain-foundations/03-nodes/README.md"
    click n_7ce17b1f0f "https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-blockchain-foundations/04-blockchain-layers/README.md"
    click n_758d577828 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-blockchain-foundations/05-blockchain-triangle/README.md"
    click n_fdba59e85e "https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-blockchain-foundations/06-smart-contract/README.md"
    click n_ddac7bdc36 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/02-cryptography-and-data-structures/01-hash/README.md"
    click n_4b1ae04c2f "https://github.com/0xSix9/Blockchain-Concepts/blob/main/02-cryptography-and-data-structures/02-keccak-256/README.md"
    click n_8e75eeef4e "https://github.com/0xSix9/Blockchain-Concepts/blob/main/02-cryptography-and-data-structures/03-ecdsa/README.md"
    click n_cfb162cdaa "https://github.com/0xSix9/Blockchain-Concepts/blob/main/02-cryptography-and-data-structures/04-merkle-tree/README.md"
    click n_e90393a0eb "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/01-evm/README.md"
    click n_53f4ec5ccb "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/02-accounts/README.md"
    click n_24607070bb "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/02-accounts/01-multisig-contracts/README.md"
    click n_90d743d1f1 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/03-transactions/README.md"
    click n_92b7a0e396 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/03-transactions/01-atomic-transactions/README.md"
    click n_f297a91e6b "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/04-evm-architecture/README.md"
    click n_50ebb375e8 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-ethereum-execution/05-bytecode-and-opcodes/README.md"
    click n_3e9c3536e1 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/04-ethereum-state-and-data-structures/01-merkle-patricia-trie/README.md"
    click n_060f78e090 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/01-proof-of-work/README.md"
    click n_677a3d75e4 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/02-proof-of-stake/README.md"
    click n_517cbe0192 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/03-beacon-chain/README.md"
    click n_d6ac8077e8 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/04-hard-fork-soft-fork/README.md"
    click n_1e92fed8c6 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/05-eip-1559/README.md"
    click n_853ff5bb7f "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/06-eip-4844/README.md"
    click n_d8e350f883 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/05-consensus-and-protocol-upgrades/07-blobs/README.md"
    click n_c47c1c779b "https://github.com/0xSix9/Blockchain-Concepts/blob/main/06-tokens-and-standards/01-token/README.md"
    click n_b07b166754 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/07-scaling/01-layer2/README.md"
    click n_24a4ee3a00 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/07-scaling/02-data-availability/README.md"
    click n_1391b25f1c "https://github.com/0xSix9/Blockchain-Concepts/blob/main/07-scaling/03-rollups/README.md"
    click n_d080f78982 "https://github.com/0xSix9/Blockchain-Concepts/blob/main/08-oracles-and-interoperability/01-oracles/README.md"
    click n_ad60aadfeb "https://github.com/0xSix9/Blockchain-Concepts/blob/main/09-decentralized-storage-and-off-chain-data/01-decentralized-storage/README.md"
    classDef root fill:#0b3d2e,stroke:#35c98a,stroke-width:2px,color:#ffffff
    classDef section fill:#14532d,stroke:#35c98a,color:#ffffff
    classDef lesson fill:#e7f6ee,stroke:#35c98a,color:#0b3d2e
```

<!-- CONCEPT-MAP:END -->

## Contents

<!-- CONTENTS:START -->

### 01 · Blockchain foundations

- [01 · What Is a Blockchain?](01-blockchain-foundations/01-blockchain/README.md)
- [02 · Distributed Ledger Technology (DLT)](01-blockchain-foundations/02-distributed-ledger-technology/README.md)
- [03 · Blockchain Nodes](01-blockchain-foundations/03-nodes/README.md)
- [04 · Blockchain Layers](01-blockchain-foundations/04-blockchain-layers/README.md)
- [05 · Blockchain Triangle: Features and Trade-offs](01-blockchain-foundations/05-blockchain-triangle/README.md)
- [06 · Smart Contracts](01-blockchain-foundations/06-smart-contract/README.md)

### 02 · Cryptography and data structures

- [01 · Hash Functions](02-cryptography-and-data-structures/01-hash/README.md)
- [02 · Keccak-256](02-cryptography-and-data-structures/02-keccak-256/README.md)
- [03 · ECDSA](02-cryptography-and-data-structures/03-ecdsa/README.md)
- [04 · Merkle Trees](02-cryptography-and-data-structures/04-merkle-tree/README.md)

### 03 · Ethereum execution

- [01 · Ethereum Virtual Machine (EVM)](03-ethereum-execution/01-evm/README.md)
- [02 · Ethereum Accounts](03-ethereum-execution/02-accounts/README.md)
  - [Multisig Contracts: Owners, Thresholds, Signatures, and Security](03-ethereum-execution/02-accounts/01-multisig-contracts/README.md)
- [03 · Transactions](03-ethereum-execution/03-transactions/README.md)
  - [Atomic Transactions and Transaction Atomicity](03-ethereum-execution/03-transactions/01-atomic-transactions/README.md)
- [04 · EVM Architecture](03-ethereum-execution/04-evm-architecture/README.md)
- [05 · Bytecode and Opcodes: Reading the EVM's Instructions](03-ethereum-execution/05-bytecode-and-opcodes/README.md)

### 04 · Ethereum state and data structures

- [01 · Merkle Patricia Trie](04-ethereum-state-and-data-structures/01-merkle-patricia-trie/README.md)

### 05 · Consensus and protocol upgrades

- [01 · Consensus Mechanism (Proof of Work) — PoW](05-consensus-and-protocol-upgrades/01-proof-of-work/README.md)
- [02 · Consensus Mechanism (Proof of Stake) — PoS](05-consensus-and-protocol-upgrades/02-proof-of-stake/README.md)
- [03 · Beacon Chain](05-consensus-and-protocol-upgrades/03-beacon-chain/README.md)
- [04 · Hard Forks and Soft Forks](05-consensus-and-protocol-upgrades/04-hard-fork-soft-fork/README.md)
- [05 · EIP-1559](05-consensus-and-protocol-upgrades/05-eip-1559/README.md)
- [06 · EIP-4844](05-consensus-and-protocol-upgrades/06-eip-4844/README.md)
- [07 · Blobs](05-consensus-and-protocol-upgrades/07-blobs/README.md)

### 06 · Tokens and standards

- [01 · Tokens and Ethereum Standards](06-tokens-and-standards/01-token/README.md)

### 07 · Scaling

- [01 · Layer 2](07-scaling/01-layer2/README.md)
- [02 · Data Availability](07-scaling/02-data-availability/README.md)
- [03 · Rollups](07-scaling/03-rollups/README.md)

### 08 · Oracles and interoperability

- [01 · Oracles and Chainlink](08-oracles-and-interoperability/01-oracles/README.md)

### 09 · Decentralized storage and off chain data

- [01 · Decentralized Storage: IPFS, Filecoin, and the Data Layer of Web3](09-decentralized-storage-and-off-chain-data/01-decentralized-storage/README.md)

<!-- CONTENTS:END -->

## Adding a concept

1. Create a numbered folder inside the right section, for example `03-ethereum-execution/06-gas/`. To add a sub-concept, create the numbered folder inside an existing lesson folder instead.
2. Add a `README.md` inside it that starts with the concept title as a heading, for example `# Gas and Gas Fees`.
3. Commit and push to `main`.

That is all. A GitHub Actions workflow rescans the folders and updates the concept map and contents above automatically, so never edit the regions between the `CONCEPT-MAP` and `CONTENTS` markers by hand.
