# Atomic Transactions and Transaction Atomicity

## What Is Transaction Atomicity?

**Atomicity** is the all-or-nothing property of an operation: either the operation completes and its intended state changes are applied, or it fails and those changes are rolled back.

In Ethereum, transaction atomicity means that the state changes produced by a transaction's EVM execution are treated as one unit. If the top-level execution finishes successfully, its changes are applied. If the top-level execution reverts or fails during execution, the changes made by that execution are discarded.

This property lets one transaction contain several connected operations without leaving the blockchain in a partially completed state when the overall operation fails.

> **Important distinction:** Atomicity does not mean that a failed Ethereum transaction has no effect at all. The sender's transaction nonce is consumed and the sender still pays for the gas used. What is rolled back is the state change made by the transaction's execution.

## 1. Why Does Atomicity Exist?

Many blockchain operations involve more than one state change.

Imagine a user wants to exchange Token A for Token B. The operation may involve:

1. Sending Token A into a liquidity pool.
2. The pool calculating the exchange.
3. The pool sending Token B to the user.
4. The transaction checking whether the user received at least the minimum acceptable amount.

These steps are connected. Receiving Token A without receiving the expected Token B would leave the user with an incomplete exchange.

Atomicity gives the operation one overall outcome. If every required step succeeds, the changes are applied together. If a required step causes the top-level transaction to revert, the execution changes are rolled back rather than leaving only some of the steps applied.

Without this property, applications would need to manage partially completed operations and the inconsistent intermediate states they could create.

## 2. How Does Atomicity Work in Ethereum?

A simplified Ethereum transaction has two relevant stages:

- **Transaction processing:** the network checks whether the transaction is valid and accounts for items such as the sender's nonce and gas payment.
- **EVM execution:** the transaction's requested action runs. It may transfer value, update contract storage, emit logs, create contracts, or call other contracts.

During execution, changes are made to the transaction's evolving state. They become part of the resulting Ethereum state only if the top-level execution succeeds.

The simplified outcome is:

| Execution result | What happens |
|---|---|
| **Success** | The execution's state changes are applied. |
| **Revert / execution failure** | The execution's state changes are rolled back. |
| **Invalid transaction before execution** | The transaction is rejected and is not executed as a valid transaction. |

The network does not normally keep half of a top-level transaction's execution just because some earlier step completed before a later step failed.

## 3. The All-or-Nothing Flow

The following diagram shows the simplified lifecycle of an Ethereum transaction from the point of view of atomicity.

```mermaid
flowchart TD
    A["Transaction is accepted for processing"] --> B["Transaction processing<br/>nonce and gas accounting"]
    B --> C["EVM executes the requested operation"]
    C --> D{"Does top-level execution succeed?"}
    D -->|Yes| E["Apply execution state changes"]
    D -->|No: revert or failure| F["Roll back execution state changes"]
    E --> G["Transaction receipt: status 1"]
    F --> H["Transaction receipt: status 0"]
    G --> I["Unused gas is accounted for"]
    H --> J["Gas used is still charged"]
    I --> K["Transaction processing is complete"]
    J --> K
```

This diagram is simplified: transaction validation, fee accounting, gas refunds, and execution have more detailed protocol rules. Its main purpose is to show which part of the operation is rolled back.

## 4. What Gets Reverted — and What Does Not?

This is one of the most important details to understand.

When a top-level EVM execution reverts, changes made by that execution are discarded. Depending on what the transaction attempted, this includes:

- Token and ETH balance changes made during execution.
- Smart-contract storage updates.
- Contract creations performed during the execution.
- Event logs produced by the reverted execution.

However, a failed execution does not make the transaction disappear:

- **The sender's nonce is consumed.** The sender cannot use the same transaction sequence number again.
- **Gas is still charged.** Validators and the network have performed work to process the transaction.
- **The failed transaction can still be included in a block.** Its receipt records that execution failed.

For an ordinary EVM revert, the sender pays for the gas that was used before the revert; unused gas is not charged as used. If execution runs out of gas, the gas allocated to the failing execution is consumed. The exact accounting depends on the type and stage of failure.

So the accurate mental model is not "everything goes back exactly as if the transaction never existed." It is:

**The execution's application-level state changes are rolled back, while transaction-level accounting such as the sender's nonce and gas fee remains.**

## 5. What Happens When One Contract Call Fails?

An Ethereum transaction can trigger a chain of contract calls. For example:

- A router calls a token contract.
- The router then calls a liquidity pool.
- The pool calls another contract as part of the operation.

A failure in an inner call does not always have to make the entire transaction fail.

Consider two possible outcomes:

### Case A — The failure propagates

A contract calls another contract. The second contract reverts, and the first contract does not handle the failure. The failure propagates up through the call chain and causes the top-level transaction to revert.

The execution changes made by the transaction are rolled back.

### Case B — The caller handles the failure

A contract calls another contract, and that inner call fails. The caller detects the failure, handles it, and continues its own execution successfully.

In this case, the failed inner call's changes are rolled back, but the caller may still complete the overall transaction. State changes made by the successful parts of the transaction can be applied.

This is why it is useful to distinguish **a call failing** from **the entire transaction failing**. Atomicity applies to the relevant execution scope: a failed inner call is rolled back, while the top-level transaction's final result depends on whether the failure is allowed to propagate or is handled.

## 6. A Simple Example: A Token Swap

Suppose a user submits one transaction to exchange Token A for Token B through a decentralized exchange.

The transaction performs these operations:

1. The user authorizes or transfers Token A as required by the swap flow.
2. The exchange processes the trade.
3. The exchange calculates the amount of Token B to return.
4. The transaction checks the user's minimum acceptable output.

Imagine the market price changes before execution, and the trade would return less Token B than the user's minimum.

The swap is rejected and the top-level execution reverts. The Token A and Token B balance changes made by that execution are rolled back. The user does not end up in a state where Token A was taken but the failed swap did not deliver the expected Token B.

The user still pays the gas cost of the failed transaction.

This is a practical example of atomicity: several connected operations are executed as one transaction with one overall success or failure result.

## 7. Atomicity and DeFi

DeFi uses transaction atomicity extensively because many financial operations consist of several dependent steps.

### Flash loans

A flash loan can provide assets to a receiver, allow it to perform operations, and require repayment before the transaction finishes. If the required repayment cannot be completed and the failure reaches the top-level execution, the transaction reverts. The loan and the other execution changes do not remain as a partially completed operation.

### Liquidations

A liquidation can involve repaying debt, receiving collateral, and performing another operation with that collateral. Keeping these steps within one transaction allows the overall operation to fail without leaving only some of its execution changes applied.

### DEX swaps

A swap can involve multiple contracts and checks. Atomic execution makes it possible to apply the trade as one operation rather than leaving the user with only part of the intended swap.

These are applications of a general Ethereum execution property. Atomicity itself is not a DeFi-only feature.

## 8. Atomicity Is Not the Same as Finality

Atomicity and finality describe different things:

| Concept | Main question it answers |
|---|---|
| **Atomicity** | Does the operation complete as a whole, or are its execution changes rolled back? |
| **Finality** | Has the block containing the transaction reached the network's finality guarantees? |

A transaction can execute successfully and be included in a block before that block becomes finalized. Atomicity determines the transaction's execution outcome; finality concerns the block's status in the consensus protocol.

Atomicity also does not combine separate transactions into one operation. If an application sends two independent transactions, the success of the second does not automatically undo the first.

## 9. Key Takeaways

- Atomicity is the all-or-nothing property of an operation.
- On Ethereum, a top-level transaction's EVM execution changes are applied if execution succeeds and rolled back if it reverts.
- A failed transaction can still be included in a block.
- The sender's nonce is consumed and gas is charged even when execution fails.
- A failed inner contract call can be handled by its caller; it does not always force the entire transaction to revert.
- Atomicity is used throughout Ethereum and DeFi, but it is not unique to DeFi.
- Atomicity and finality are different concepts.

## 10. Knowledge Check

Try answering these questions without looking back:

1. What does the word "atomic" mean in the context of a blockchain transaction?
2. Why can a failed Ethereum transaction still cost gas?
3. Does a failed inner contract call always cause the entire transaction to revert? Why or why not?
4. What is the difference between atomicity and finality?
5. Why is atomicity useful when a DEX performs several connected operations?
6. Does atomicity automatically combine two separate transactions into one all-or-nothing operation?

## References and Further Reading

1. [Ethereum.org — Transactions](https://ethereum.org/developers/docs/transactions/) — transaction processing, execution, receipts, and state changes.
2. [Ethereum.org — Gas and Fees](https://ethereum.org/developers/docs/gas/) — gas accounting and what happens when execution runs out of gas.
3. [EIP-140 — REVERT instruction](https://eips.ethereum.org/EIPS/eip-140) — the EVM instruction for reverting execution state changes while returning remaining gas and optional error data.
4. [EIP-658 — Embedding transaction status code in receipts](https://eips.ethereum.org/EIPS/eip-658) — receipt status values indicating top-level execution success or failure.
5. [Ethereum Whitepaper — State Transition Function](https://ethereum.org/whitepaper/) — the high-level model for applying a transaction and reverting execution changes while retaining fee payment.

---

[Back to Transactions](../README.md) · [Back to Blockchain Concepts](../../../README.md)
