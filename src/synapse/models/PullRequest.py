from synapse.models.BaseModel import SynapseBaseModel

class PullRequest(SynapseBaseModel):
    title: str
    description: str
    url: str