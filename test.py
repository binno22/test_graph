import yaml
from loguru import logger
from langchain_neo4j import Neo4jGraph

if __name__ == "__main__":
    config = yaml.safe_load(open("./config/config_file.yaml"))
    NEO4J_URI = config["neo4j"]["NEO4J_URI"]
    NEO4J_USERNAME = config["neo4j"]["NEO4J_USERNAME"]
    NEO4J_PASSWORD = config["neo4j"]["NEO4J_PASSWORD"]
    NEO4J_DATABASE = config["neo4j"]["NEO4J_DATABASE"]

    graphs = Neo4jGraph(
        url=NEO4J_URI,
        username=NEO4J_USERNAME,
        password=NEO4J_PASSWORD,
        database=NEO4J_DATABASE,
    )
    logger.info("Done")
    
    