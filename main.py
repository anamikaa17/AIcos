from metrics import get_metrics
from ai_selector import AISelector
from switch_controller import SwitchController
from consensus import run

ai = AISelector()

controller = SwitchController()

for i in range(5):

    print("\n------------------")

    metrics = get_metrics()

    print("Metrics:")
    print(metrics)

    selected = ai.choose(metrics)

    print(
        "AI Selected:",
        selected
    )

    controller.switch(selected)

    run(controller.current)