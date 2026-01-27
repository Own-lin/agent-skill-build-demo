# Core Process Analysis & Visualization

## Process Extraction Methodology
1.  **Entry Points**: Identify system entry points (e.g., `main` methods, API controllers, message handlers).
2.  **Trace Execution**: Follow the control flow through key components.
3.  **Identify Key Steps**: Abstract implementation details into high-level logical steps.
4.  **Component Interaction**: Note which classes/modules interact at each step.

## Visualization Standards
*   **Mermaid Flowcharts**: Use `graph TD` for high-level process flows.
*   **Sequence Diagrams**: Use `sequenceDiagram` for detailed component interactions.
*   **Class Diagrams**: Use `classDiagram` to show static relationships relevant to the process.

## Analysis Criteria
*   **Efficiency**: Are there redundant steps or unnecessary data transformations?
*   **Robustness**: How are errors handled at each step? Is there transactional integrity?
*   **Clarity**: Is the flow easy to follow in the code?
*   **Optimization**: Are there bottlenecks (e.g., synchronous I/O, lock contention)?

## Example Output
### Order Processing Flow
```mermaid
sequenceDiagram
    participant API as API Controller
    participant Service as Order Service
    participant Repo as Order Repository
    participant Payment as Payment Gateway

    API->>Service: Create Order(Request)
    Service->>Repo: Save(Order)
    Service->>Payment: Process Payment(Amount)
    Payment-->>Service: Success
    Service-->>API: Order Created
```
*   **Description**: The order service coordinates persistence and payment.
*   **Critique**: Synchronous payment call might be a bottleneck. Suggest using events.
