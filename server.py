"""FastMCP entry point for the Colab MCP proxy."""

from contextlib import asynccontextmanager

from fastmcp import FastMCP

from colab_mcp.session import ColabSessionProxy


@asynccontextmanager
async def lifespan(server: FastMCP):
    proxy = ColabSessionProxy()
    try:
        await proxy.start_proxy_server()
        server.mount(proxy.proxy_server)
        for middleware in proxy.middleware:
            server.add_middleware(middleware)
        yield
    finally:
        await proxy.cleanup()


mcp = FastMCP(name="ColabMCP", lifespan=lifespan)


if __name__ == "__main__":
    mcp.run()
