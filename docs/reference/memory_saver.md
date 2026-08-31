# Memory Saver

Generated from `libs/checkpoint/langgraph/checkpoint/memory/__init__.py` at tag `1.0.0`.

## class InMemorySaver(BaseCheckpointSaver[str], AbstractContextManager, AbstractAsyncContextManager)

An in-memory checkpoint saver.

This checkpoint saver stores checkpoints in memory using a defaultdict.

Note:
    Only use `InMemorySaver` for debugging or testing purposes.
    For production use cases we recommend installing [langgraph-checkpoint-postgres](https://pypi.org/project/langgraph-checkpoint-postgres/) and using `PostgresSaver` / `AsyncPostgresSaver`.

    If you are using LangSmith Deployment, no checkpointer needs to be specified. The correct managed checkpointer will be used automatically.

Args:
    serde: The serializer to use for serializing and deserializing checkpoints.

Examples:

        import asyncio

        from langgraph.checkpoint.memory import InMemorySaver
        from langgraph.graph import StateGraph

        builder = StateGraph(int)
        builder.add_node("add_one", lambda x: x + 1)
        builder.set_entry_point("add_one")
        builder.set_finish_point("add_one")

        memory = InMemorySaver()
        graph = builder.compile(checkpointer=memory)
        coro = graph.ainvoke(1, {"configurable": {"thread_id": "thread-1"}})
        asyncio.run(coro)  # Output: 2

### `InMemorySaver.get_tuple`

```python
def get_tuple(self, config: RunnableConfig) -> CheckpointTuple | None
```

Get a checkpoint tuple from the in-memory storage.

This method retrieves a checkpoint tuple from the in-memory storage based on the
provided config. If the config contains a `checkpoint_id` key, the checkpoint with
the matching thread ID and timestamp is retrieved. Otherwise, the latest checkpoint
for the given thread ID is retrieved.

Args:
    config: The config to use for retrieving the checkpoint.

Returns:
    The retrieved checkpoint tuple, or None if no matching checkpoint was found.

### `InMemorySaver.list`

```python
def list(self, config: RunnableConfig | None, *, filter: dict[str, Any] | None=None, before: RunnableConfig | None=None, limit: int | None=None) -> Iterator[CheckpointTuple]
```

List checkpoints from the in-memory storage.

This method retrieves a list of checkpoint tuples from the in-memory storage based
on the provided criteria.

Args:
    config: Base configuration for filtering checkpoints.
    filter: Additional filtering criteria for metadata.
    before: List checkpoints created before this configuration.
    limit: Maximum number of checkpoints to return.

Yields:
    An iterator of matching checkpoint tuples.

### `InMemorySaver.put`

```python
def put(self, config: RunnableConfig, checkpoint: Checkpoint, metadata: CheckpointMetadata, new_versions: ChannelVersions) -> RunnableConfig
```

Save a checkpoint to the in-memory storage.

This method saves a checkpoint to the in-memory storage. The checkpoint is associated
with the provided config.

Args:
    config: The config to associate with the checkpoint.
    checkpoint: The checkpoint to save.
    metadata: Additional metadata to save with the checkpoint.
    new_versions: New versions as of this write

Returns:
    RunnableConfig: The updated config containing the saved checkpoint's timestamp.

### `InMemorySaver.put_writes`

```python
def put_writes(self, config: RunnableConfig, writes: Sequence[tuple[str, Any]], task_id: str, task_path: str='') -> None
```

Save a list of writes to the in-memory storage.

This method saves a list of writes to the in-memory storage. The writes are associated
with the provided config.

Args:
    config: The config to associate with the writes.
    writes: The writes to save.
    task_id: Identifier for the task creating the writes.
    task_path: Path of the task creating the writes.

Returns:
    RunnableConfig: The updated config containing the saved writes' timestamp.

### `InMemorySaver.delete_thread`

```python
def delete_thread(self, thread_id: str) -> None
```

Delete all checkpoints and writes associated with a thread ID.

Args:
    thread_id: The thread ID to delete.

Returns:
    None

### `InMemorySaver.aget_tuple`

```python
async def aget_tuple(self, config: RunnableConfig) -> CheckpointTuple | None
```

Asynchronous version of `get_tuple`.

This method is an asynchronous wrapper around `get_tuple` that runs the synchronous
method in a separate thread using asyncio.

Args:
    config: The config to use for retrieving the checkpoint.

Returns:
    The retrieved checkpoint tuple, or None if no matching checkpoint was found.

### `InMemorySaver.alist`

```python
async def alist(self, config: RunnableConfig | None, *, filter: dict[str, Any] | None=None, before: RunnableConfig | None=None, limit: int | None=None) -> AsyncIterator[CheckpointTuple]
```

Asynchronous version of `list`.

This method is an asynchronous wrapper around `list` that runs the synchronous
method in a separate thread using asyncio.

Args:
    config: The config to use for listing the checkpoints.

Yields:
    An asynchronous iterator of checkpoint tuples.

### `InMemorySaver.aput`

```python
async def aput(self, config: RunnableConfig, checkpoint: Checkpoint, metadata: CheckpointMetadata, new_versions: ChannelVersions) -> RunnableConfig
```

Asynchronous version of `put`.

Args:
    config: The config to associate with the checkpoint.
    checkpoint: The checkpoint to save.
    metadata: Additional metadata to save with the checkpoint.
    new_versions: New versions as of this write

Returns:
    RunnableConfig: The updated config containing the saved checkpoint's timestamp.

### `InMemorySaver.aput_writes`

```python
async def aput_writes(self, config: RunnableConfig, writes: Sequence[tuple[str, Any]], task_id: str, task_path: str='') -> None
```

Asynchronous version of `put_writes`.

This method is an asynchronous wrapper around `put_writes` that runs the synchronous
method in a separate thread using asyncio.

Args:
    config: The config to associate with the writes.
    writes: The writes to save, each as a (channel, value) pair.
    task_id: Identifier for the task creating the writes.
    task_path: Path of the task creating the writes.

Returns:
    None

### `InMemorySaver.adelete_thread`

```python
async def adelete_thread(self, thread_id: str) -> None
```

Delete all checkpoints and writes associated with a thread ID.

Args:
    thread_id: The thread ID to delete.

Returns:
    None

## class PersistentDict(defaultdict)

Persistent dictionary with an API compatible with shelve and anydbm.

The dict is kept in memory, so the dictionary operations run as fast as
a regular dictionary.

Write to disk is delayed until close or sync (similar to gdbm's fast mode).

Input file format is automatically discovered.
Output file format is selectable between pickle, json, and csv.
All three serialization formats are backed by fast C implementations.

Adapted from https://code.activestate.com/recipes/576642-persistent-dict-with-multiple-standard-file-format/

### `PersistentDict.sync`

```python
def sync(self) -> None
```

Write dict to disk
