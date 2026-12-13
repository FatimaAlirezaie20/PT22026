import gradio as gr
from ultralytics import YOLO
from collections import Counter

model = YOLO("yolov8n.pt")  # downloads automatically on first run

def count_objects(image, conf):
    result = model(image, conf=conf)[0]
    annotated = result.plot()[:, :, ::-1].copy()
    counts = Counter(result.names[int(c)] for c in result.boxes.cls)
    if not counts:
        return annotated, "No objects detected."
    lines = [f"{name}: {n}" for name, n in counts.most_common()]
    lines.append(f"\nTotal: {sum(counts.values())}")
    return annotated, "\n".join(lines)

demo = gr.Interface(
    fn=count_objects,
    inputs=[
        gr.Image(type="pil", label="Upload a photo"),
        gr.Slider(0.1, 0.9, value=0.25, label="Confidence threshold"),
    ],
    outputs=[gr.Image(label="Detections"), gr.Textbox(label="Counts")],
    title="Object & People Counter",
    description="Upload a photo and the app counts the people and objects in it (YOLOv8).",
)

if __name__ == "__main__":
    demo.launch()