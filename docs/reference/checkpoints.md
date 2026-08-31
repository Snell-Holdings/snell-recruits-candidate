# Checkpoints

Generated from `libs/checkpoint/langgraph/checkpoint/base/__init__.py` at tag `1.0.0`.

## class CheckpointMetadata(TypedDict)

Metadata associated with a checkpoint.

## class Checkpoint(TypedDict)

State snapshot at a given point in time.

## class CheckpointTuple(NamedTuple)

A tuple containing a checkpoint and its associated data.

## class BaseCheckpointSaver(Generic[V])

Base class for creating a graph checkpointer.

Checkpointers allow LangGraph agents to persist their state
within and across multiple interactions.

Attributes:
    serde (SerializerProtocol): Serializer for encoding/decoding checkpoints.

Note:
    When creating a custom checkpoint saver, consider implementing async
    versions to avoid blocking the main thread.

### `BaseCheckpointSaver.config_specs`

```python
def config_specs(self) -> list
```

Define the configuration options for the checkpoint saver.

Returns:
    list: List of configuration field specs.

### `BaseCheckpointSaver.get`

```python
def get(self, config: RunnableConfig) -> Checkpoint | None
```

Fetch a checkpoint using the given configuration.

Args:
    config: Configuration specifying which checkpoint to retrieve.

Returns:
    The requested checkpoint, or `None` if not found.

### `BaseCheckpointSaver.get_tuple`

```python
def get_tuple(self, config: RunnableConfig) -> CheckpointTuple | None
```

Fetch a checkpoint tuple using the given configuration.

Args:
    config: Configuration specifying which checkpoint to retrieve.

Returns:
    The requested checkpoint tuple, or `None` if not found.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.list`

```python
def list(self, config: RunnableConfig | None, *, filter: dict[str, Any] | None=None, before: RunnableConfig | None=None, limit: int | None=None) -> Iterator[CheckpointTuple]
```

List checkpoints that match the given criteria.

Args:
    config: Base configuration for filtering checkpoints.
    filter: Additional filtering criteria.
    before: List checkpoints created before this configuration.
    limit: Maximum number of checkpoints to return.

Returns:
    Iterator of matching checkpoint tuples.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.put`

```python
def put(self, config: RunnableConfig, checkpoint: Checkpoint, metadata: CheckpointMetadata, new_versions: ChannelVersions) -> RunnableConfig
```

Store a checkpoint with its configuration and metadata.

Args:
    config: Configuration for the checkpoint.
    checkpoint: The checkpoint to store.
    metadata: Additional metadata for the checkpoint.
    new_versions: New channel versions as of this write.

Returns:
    RunnableConfig: Updated configuration after storing the checkpoint.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.put_writes`

```python
def put_writes(self, config: RunnableConfig, writes: Sequence[tuple[str, Any]], task_id: str, task_path: str='') -> None
```

Store intermediate writes linked to a checkpoint.

Args:
    config: Configuration of the related checkpoint.
    writes: List of writes to store.
    task_id: Identifier for the task creating the writes.
    task_path: Path of the task creating the writes.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.delete_thread`

```python
def delete_thread(self, thread_id: str) -> None
```

Delete all checkpoints and writes associated with a specific thread ID.

Args:
    thread_id: The thread ID whose checkpoints should be deleted.

### `BaseCheckpointSaver.aget`

```python
async def aget(self, config: RunnableConfig) -> Checkpoint | None
```

Asynchronously fetch a checkpoint using the given configuration.

Args:
    config: Configuration specifying which checkpoint to retrieve.

Returns:
    The requested checkpoint, or `None` if not found.

### `BaseCheckpointSaver.aget_tuple`

```python
async def aget_tuple(self, config: RunnableConfig) -> CheckpointTuple | None
```

Asynchronously fetch a checkpoint tuple using the given configuration.

Args:
    config: Configuration specifying which checkpoint to retrieve.

Returns:
    The requested checkpoint tuple, or `None` if not found.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.alist`

```python
async def alist(self, config: RunnableConfig | None, *, filter: dict[str, Any] | None=None, before: RunnableConfig | None=None, limit: int | None=None) -> AsyncIterator[CheckpointTuple]
```

Asynchronously list checkpoints that match the given criteria.

Args:
    config: Base configuration for filtering checkpoints.
    filter: Additional filtering criteria for metadata.
    before: List checkpoints created before this configuration.
    limit: Maximum number of checkpoints to return.

Returns:
    Async iterator of matching checkpoint tuples.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.aput`

```python
async def aput(self, config: RunnableConfig, checkpoint: Checkpoint, metadata: CheckpointMetadata, new_versions: ChannelVersions) -> RunnableConfig
```

Asynchronously store a checkpoint with its configuration and metadata.

Args:
    config: Configuration for the checkpoint.
    checkpoint: The checkpoint to store.
    metadata: Additional metadata for the checkpoint.
    new_versions: New channel versions as of this write.

Returns:
    RunnableConfig: Updated configuration after storing the checkpoint.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.aput_writes`

```python
async def aput_writes(self, config: RunnableConfig, writes: Sequence[tuple[str, Any]], task_id: str, task_path: str='') -> None
```

Asynchronously store intermediate writes linked to a checkpoint.

Args:
    config: Configuration of the related checkpoint.
    writes: List of writes to store.
    task_id: Identifier for the task creating the writes.
    task_path: Path of the task creating the writes.

Raises:
    NotImplementedError: Implement this method in your custom checkpoint saver.

### `BaseCheckpointSaver.adelete_thread`

```python
async def adelete_thread(self, thread_id: str) -> None
```

Delete all checkpoints and writes associated with a specific thread ID.

Args:
    thread_id: The thread ID whose checkpoints should be deleted.

### `BaseCheckpointSaver.get_next_version`

```python
def get_next_version(self, current: V | None, channel: None) -> V
```

Generate the next version ID for a channel.

Default is to use integer versions, incrementing by `1`. If you override, you can use `str`/`int`/`float`
versions, as long as they are monotonically increasing.

Args:
    current: The current version identifier (`int`, `float`, or `str`).
    channel: Deprecated argument, kept for backwards compatibility.

Returns:
    V: The next version identifier, which must be increasing.

## class EmptyChannelError(Exception)

Raised when attempting to get the value of a channel that hasn't been updated
for the first time yet.

## `get_checkpoint_id`

```python
def get_checkpoint_id(config: RunnableConfig) -> str | None
```

Get checkpoint ID.

## `get_checkpoint_metadata`

```python
def get_checkpoint_metadata(config: RunnableConfig, metadata: CheckpointMetadata) -> CheckpointMetadata
```

Get checkpoint metadata in a backwards-compatible manner.

## `get_serializable_checkpoint_metadata`

```python
def get_serializable_checkpoint_metadata(config: RunnableConfig, metadata: CheckpointMetadata) -> CheckpointMetadata
```

Get checkpoint metadata in a backwards-compatible manner.

## `create_checkpoint`

```python
def create_checkpoint(checkpoint: Checkpoint, channels: Mapping[str, ChannelProtocol] | None, step: int, *, id: str | None=None) -> Checkpoint
```

Create a checkpoint for the given channels.
