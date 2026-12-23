import networkx as nx

def build_dependency_graph(dependencies, validation):

    graph = nx.DiGraph()

    for dep in dependencies:
        if dep["relationship"] == "CONTAINS":
            graph.add_node(dep["source"],type="JCL_JOB")
            graph.add_node(dep["target"],type= "JCL_STEP")

        elif dep["relationship"] == "EXECUTES":
            graph.add_node(dep["source"],type="JCL_STEP")
            graph.add_node(dep["target"],type= "COBOL_PROGRAM")

        elif dep["relationship"] == "CALLS":
            graph.add_node(dep["source"],type="COBOL_PROGRAM")
            graph.add_node(dep["target"],type= "COBOL_PROGRAM")

        graph.add_edge(dep["source"],dep["target"],
                    relationship=dep["relationship"],
                    evidence=dep["evidence"])

    for val in validation:
        graph.nodes[val["program"]]["status"] = val["status"] 
         

    return graph

def analyse_impact(graph, program_name):

    program_data = {}

    ans = list(nx.ancestors(graph, program_name))
    des = list(nx.descendants(graph, program_name))

    affected_jobs = [node for node in ans if graph.nodes[node]["type"] == "JCL_JOB"]
    dependent_programs = [node for node in des if graph.nodes[node]["type"] == "COBOL_PROGRAM"]
    unresolved_dependencies = [node for node in des
        if graph.nodes[node].get("status") == "UNRESOLVED"
        ]
    program_status = graph.nodes[program_name].get("status", "NOT_VALIDATED")

    program_data["program"] = program_name
    program_data["program_status"] = program_status
    program_data["affected_jobs"] = affected_jobs
    program_data["dependent_programs"] = dependent_programs
    program_data["unresolved_dependencies"] = unresolved_dependencies



    return program_data


dependencies = [
    {
        "source": "WITHDRAW",
        "target": "STEP01",
        "relationship": "CONTAINS",
        "evidence": {
            "file": "withdrawal.jcl",
            "line": 2,
            "source": "//STEP01 EXEC PGM=WITHDRAWAL"
        }
    },
    {
        "source": "STEP01",
        "target": "WITHDRAWAL",
        "relationship": "EXECUTES",
        "evidence": {
            "file": "withdrawal.jcl",
            "line": 2,
            "source": "//STEP01 EXEC PGM=WITHDRAWAL"
        }
    },
    {
        "source": "WITHDRAW",
        "target": "STEP02",
        "relationship": "CONTAINS",
        "evidence": {
            "file": "withdrawal.jcl",
            "line": 7,
            "source": "//STEP02 EXEC PGM=ACCOUNT-VALIDATOR"
        }
    },
    {
        "source": "STEP02",
        "target": "ACCOUNT-VALIDATOR",
        "relationship": "EXECUTES",
        "evidence": {
            "file": "withdrawal.jcl",
            "line": 7,
            "source": "//STEP02 EXEC PGM=ACCOUNT-VALIDATOR"
        }
    },
    {
        "source": "WITHDRAWAL",
        "target": "TRANSACTION-LOGGER",
        "relationship": "CALLS",
        "evidence": {
            "file": "withdrawal.cbl",
            "line": 20,
            "source": "CALL 'TRANSACTION-LOGGER'"
        }
    },
    {
        "source": "WITHDRAWAL",
        "target": "ACCOUNT-VALIDATOR",
        "relationship": "CALLS",
        "evidence": {
            "file": "withdrawal.cbl",
            "line": 31,
            "source": "CALL 'ACCOUNT-VALIDATOR'"
        }
    }
]

validation = [
    {
        "program": "WITHDRAWAL",
        "status": "FOUND"
    },
    {
        "program": "TRANSACTION-LOGGER",
        "status": "FOUND"
    },
    {
        "program": "ACCOUNT-VALIDATOR",
        "status": "UNRESOLVED"
    }
]

graph = build_dependency_graph(dependencies, validation)

impact = analyse_impact(graph, "ACCOUNT-VALIDATOR")
print(impact)
