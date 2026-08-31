# Types

Generated from `libs/langgraph/langgraph/types.py` at tag `1.0.0`.

## class RetryPolicy(NamedTuple)

Configuration for retrying nodes.

**Added in version 0.2.24**

## class CachePolicy(Generic[KeyFuncT])

Configuration for caching nodes.

## class Interrupt()

Information about an interrupt that occurred in a node.

**Added in version 0.2.24**

**Changed in version v0.4.0**

* `interrupt_id` was introduced as a property

**Changed in version v0.6.0**

The following attributes have been removed:

* `ns`
* `when`
* `resumable`
* `interrupt_id`, deprecated in favor of `id`

## class PregelTask(NamedTuple)

A Pregel task.

## class CacheKey(NamedTuple)

Cache key for a task.

## class StateSnapshot(NamedTuple)

Snapshot of the state of the graph at the beginning of a step.

## class Send()

A message or packet to send to a specific node in the graph.

The `Send` class is used within a `StateGraph`'s conditional edges to
dynamically invoke a node with a custom state at the next step.

Importantly, the sent state can differ from the core graph's state,
allowing for flexible and dynamic workflow management.

One such example is a "map-reduce" workflow where your graph invokes
the same node multiple times in parallel with different states,
before aggregating the results back into the main graph's state.

Attributes:
    node (str): The name of the target node to send the message to.
    arg (Any): The state or message to send to the target node.

Examples:
    >>> from typing import Annotated
    >>> import operator
    >>> class OverallState(TypedDict):
    ...     subjects: list[str]
    ...     jokes: Annotated[list[str], operator.add]
    >>> from langgraph.types import Send
    >>> from langgraph.graph import END, START
    >>> def continue_to_jokes(state: OverallState):
    ...     return [Send("generate_joke", {"subject": s}) for s in state["subjects"]]
    >>> from langgraph.graph import StateGraph
    >>> builder = StateGraph(OverallState)
    >>> builder.add_node("generate_joke", lambda state: {"jokes": [f"Joke about {state['subject']}"]})
    >>> builder.add_conditional_edges(START, continue_to_jokes)
    >>> builder.add_edge("generate_joke", END)
    >>> graph = builder.compile()
    >>>
    >>> # Invoking with two subjects results in a generated joke for each
    >>> graph.invoke({"subjects": ["cats", "dogs"]})
    {'subjects': ['cats', 'dogs'], 'jokes': ['Joke about cats', 'Joke about dogs']}

## class Command(Generic[N], ToolOutputMixin)

One or more commands to update the graph's state and send messages to nodes.

**Added in version 0.2.24**

Args:
    graph: graph to send the command to. Supported values are:

        - `None`: the current graph
        - `Command.PARENT`: closest parent graph
    update: Update to apply to the graph's state.
    resume: Value to resume execution with. To be used together with `interrupt()`.
        Can be one of the following:

        - Mapping of interrupt ids to resume values
        - A single value with which to resume the next interrupt
    goto: Can be one of the following:

        - Name of the node to navigate to next (any node that belongs to the specified `graph`)
        - Sequence of node names to navigate to next
        - `Send` object (to execute a node with the input provided)
        - Sequence of `Send` objects

## `interrupt`

```python
def interrupt(value: Any) -> Any
```

Interrupt the graph with a resumable exception from within a node.

The `interrupt` function enables human-in-the-loop workflows by pausing graph
execution and surfacing a value to the client. This value can communicate context
or request input required to resume execution.

In a given node, the first invocation of this function raises a `GraphInterrupt`
exception, halting execution. The provided `value` is included with the exception
and sent to the client executing the graph.

A client resuming the graph must use the `Command`
primitive to specify a value for the interrupt and continue execution.
The graph resumes from the start of the node, **re-executing** all logic.

If a node contains multiple `interrupt` calls, LangGraph matches resume values
to interrupts based on their order in the node. This list of resume values
is scoped to the specific task executing the node and is not shared across tasks.

To use an `interrupt`, you must enable a checkpointer, as the feature relies
on persisting the graph state.

Example:
    ```python
    import uuid
    from typing import Optional
    from typing_extensions import TypedDict

    from langgraph.checkpoint.memory import InMemorySaver
    from langgraph.constants import START
    from langgraph.graph import StateGraph
    from langgraph.types import interrupt, Command

    class State(TypedDict):
        """The graph state."""

        foo: str
        human_value: Optional[str]
        """Human value will be updated using an interrupt."""

    def node(state: State):
        answer = interrupt(
            # This value will be sent to the client
            # as part of the interrupt information.
            "what is your age?"
        )
        print(f"> Received an input from the interrupt: {answer}")
        return {"human_value": answer}

    builder = StateGraph(State)
    builder.add_node("node", node)
    builder.add_edge(START, "node")

    # A checkpointer must be enabled for interrupts to work!
    checkpointer = InMemorySaver()
    graph = builder.compile(checkpointer=checkpointer)

    config = {
        "configurable": {
            "thread_id": uuid.uuid4(),
        }
    }

    for chunk in graph.stream({"foo": "abc"}, config):
        print(chunk)

    # > {'__interrupt__': (Interrupt(value='what is your age?', id='45fda8478b2ef754419799e10992af06'),)}

    command = Command(resume="some input from a human!!!")

    for chunk in graph.stream(Command(resume="some input from a human!!!"), config):
        print(chunk)

    # > Received an input from the interrupt: some input from a human!!!
    # > {'node': {'human_value': 'some input from a human!!!'}}
    ```

Args:
    value: The value to surface to the client when the graph is interrupted.

Returns:
    Any: On subsequent invocations within the same node (same task to be precise), returns the value provided during the first invocation

Raises:
    GraphInterrupt: On the first invocation within the node, halts execution and surfaces the provided value to the client.
