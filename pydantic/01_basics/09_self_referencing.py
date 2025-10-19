from pydantic import BaseModel
from typing import Optional,List



class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[List["Comment"]]=None
# resolve forward refs

Comment.model_rebuild()

comment = Comment(
    id=12,
    content="First comment",
    replies=[
        Comment(
            id=21,
            content="first Reply"
        ),
        Comment(
            id=54,
            content="second replay",
            replies=[
                Comment(
                    id=65,
                    content="first nested reply"
                )
            ]
        )
    ]
)
print(comment)