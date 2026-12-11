from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list["HTMLNode"], props: dict[str, str] | None = None) -> None:
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self) -> str:
        if self.tag is None or len(self.tag) == 0 or self.tag.isspace == True:
            raise ValueError("No tag provided")
        if self.children is None or len(self.children) == 0:
            raise ValueError("No children node provided")

        result = f"<{self.tag}{self.props_to_html()}>"
        for child in self.children:
            result += child.to_html()
        result += f"</{self.tag}>"
        return result

    def __repr__(self) -> str:
        return f"ParentNode(tag: {self.tag}, children: {self.children}, properties: {self.props})"
