import asyncio # <--- 1. Make sure this is imported
from sqlalchemy.ext.asyncio import async_engine_from_config # <--- 2. Use the ASYNC version
from sqlalchemy import pool
from logging.config import fileConfig
from alembic import context
from database import Base 
from models import * # Import your models here so Alembic can see them

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

# --- 3. THE ASYNC FIX STARTS HERE ---

def do_run_migrations(connection):
    context.configure(
        connection=connection, 
        target_metadata=target_metadata,
        render_as_batch=True  # <--- CRITICAL FOR SQLITE
    )

    with context.begin_transaction():
        context.run_migrations()

async def run_migrations_online() -> None:
    """Run migrations in 'online' mode using an Async Engine."""
    
    # Create the Async Engine
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        # This 'run_sync' call is the magic bridge that stops the Greenlet error
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()

# --- 4. UPDATE THE EXECUTION LOGIC AT THE BOTTOM ---

if context.is_offline_mode():
    run_migrations_offline()
else:
    # We must use asyncio.run to start the async function
    asyncio.run(run_migrations_online())