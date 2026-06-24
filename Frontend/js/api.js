const BASE_URL = "http://localhost:8000";

async function getArchitectures() {
    const response = await fetch(`${BASE_URL}/architectures`);
    return await response.json();
}

async function getArchitecture(architectureId) {
    const response = await fetch(`${BASE_URL}/architectures/${architectureId}`);
    return await response.json();
}

async function getComponents(architectureId) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/components`
    );

    return await response.json();
}

async function createArchitecture(name, description) {
    const response = await fetch(`${BASE_URL}/architectures`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            "name": name,
            "description": description
        })
    });

    if (!response.ok) {
        throw new Error("Failed to create architecture");
    }

    return await response.json();
}

async function createComponent(architectureId, name, componentType) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/components`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                component_type: componentType
            })
        }
    );

    const data = await response.json();

    console.log("Response:", data);

    if (!response.ok) {
        throw new Error(JSON.stringify(data));
    }

    return data;
}

async function getConnections(architectureId) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/connections`
    );

    return await response.json();
}

async function getAnalysis(architectureId) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/analysis`
    );

    return await response.json();
}

async function getSummary(architectureId) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/summary`
    );

    return await response.json();
}

async function createConnection(
    architectureId,
    sourceComponentId,
    targetComponentId
) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/connections`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                source_component_id: sourceComponentId,
                target_component_id: targetComponentId
            })
        }
    );

    return await response.json();
}

async function deleteComponent(componentId) {
    await fetch(`${BASE_URL}/components/${componentId}`, {
        method: "DELETE"
    });
}

async function deleteConnection(connectionId) {
    await fetch(
        `${BASE_URL}/connections/${connectionId}`,
        {
            method: "DELETE"
        }
    );
}

async function getGraph(architectureId) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/graph`
    );

    return await response.json();
}

async function updateComponent(
    componentId,
    name,
    componentType
) {
    const response = await fetch(
        `${BASE_URL}/components/${componentId}`,
        {
            method: "PATCH",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                name: name,
                component_type: componentType
            })
        }
    );

    return await response.json();
}

async function getAIAnalysis(architectureId) {
    const response = await fetch(
        `${BASE_URL}/architectures/${architectureId}/ai-analysis`
    );
    if (!response.ok) {
        throw new Error("Failed to fetch AI analysis diagnostics.");
    }
    return await response.json();
}