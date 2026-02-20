from mcp_arena.presents import LocalOperationsMCPServer

server = LocalOperationsMCPServer(host="localhost", port=8000)

if __name__ == "__main__":
    server.run(transport="streamable-http")