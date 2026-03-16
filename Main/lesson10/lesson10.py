class PromptBuilder:
    def __init__(self, template):
        self.template = template

    def build_prompt(self, role, language, question):
        final_prompt = self.template
        final_prompt = final_prompt.replace("{role}", role)
        final_prompt = final_prompt.replace("{language}", language)
        final_prompt = final_prompt.replace("{question}", question)
        return final_prompt


sablon = "Sən bir {role} kimi davranmalısan. Aşağıdakı suala {language} dilində cavab ver: {question}"
my_prompt_builder = PromptBuilder(sablon)

yekun_prompt = my_prompt_builder.build_prompt(
    role="Süni İntellekt Mühəndisi",
    language="Azərbaycan",
    question="Transformer arxitekturası nədir?"
)

print(yekun_prompt)