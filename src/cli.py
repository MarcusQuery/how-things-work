from __future__ import annotations

import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from src.config import Settings
from src.utils import setup_logging, get_logger

app = typer.Typer(
    name="how-things-work",
    help="AI-assisted faceless YouTube Shorts production pipeline",
    add_completion=False,
)
console = Console()
logger = get_logger(__name__)


def load_settings(config_path: Path = Path("config/config.yaml")) -> Settings:
    if not config_path.exists():
        console.print(f"[red]Config not found: {config_path}[/red]")
        console.print("Run from project root or specify --config")
        raise typer.Exit(1)
    settings = Settings.from_yaml_with_env(config_path)
    errors = settings.validate_consistency()
    if errors:
        for err in errors:
            console.print(f"[yellow]Config warning: {err}[/yellow]")
    setup_logging(settings)
    return settings


@app.callback()
def main(
    config: Path = typer.Option(
        Path("config/config.yaml"), "--config", "-c", help="Config file path"
    ),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output"),
):
    """How Things Work — YouTube Shorts production pipeline"""
    pass


@app.command()
def research(
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
    output: Path = typer.Option(None, "--output", "-o", help="Output JSON file"),
    days: int = typer.Option(7, "--days", "-d", help="Lookback days"),
    min_score: float = typer.Option(0.3, "--min-score", help="Minimum relevance score"),
):
    """Run weekly topic research from RSS feeds"""
    settings = load_settings(config)
    console.print("[bold blue]Running topic research...[/bold blue]")
    console.print(f"Feeds: {len([f for f in settings.feeds if f.enabled])} enabled")
    console.print(f"Lookback: {days} days")
    console.print(f"Min score: {min_score}")

    from src.research import run_research
    report = run_research(settings, days=days, min_score=min_score)

    if output:
        import json
        output.write_text(json.dumps(report, indent=2, default=str))
        console.print(f"[green]Report saved to {output}[/green]")
    else:
        console.print(f"[green]Found {len(report.candidates)} candidates[/green]")
        table = Table(title="Top Candidates")
        table.add_column("Rank")
        table.add_column("Title")
        table.add_column("Feed")
        table.add_column("Score")
        table.add_column("Type")
        for i, c in enumerate(report.candidates[:10], 1):
            table.add_row(
                str(i),
                c.title[:60],
                c.feed_name,
                f"{c.relevance_score:.3f}",
                c.topic_type,
            )
        console.print(table)


@app.command()
def factcheck(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Run technical research, fact-checking, and creative engine for approved topic"""
    settings = load_settings(config)
    console.print(f"[bold blue]Fact-checking topic: {topic}[/bold blue]")

    from src.factcheck import run_factcheck
    result = run_factcheck(settings, topic)

    report = result["technical_report"]
    qa_report = result["qa_report"]

    console.print(f"[green]Technical report generated[/green]")
    console.print(f"Claims: {len(report.claims)}")
    console.print(f"Uncertainties: {len(report.uncertainties)}")
    console.print(f"[green]Creative engine complete[/green]")
    console.print(f"Story blueprint: {result['story_blueprint'].topic}")
    console.print(f"Visual bible: {len(result['visual_bible'].geometry)} components")
    console.print(f"Storyboard: {result['storyboard'].scene_count} scenes, {result['storyboard'].total_duration:.1f}s")
    console.print(f"Image prompts: {len(result['image_prompts'])}")
    console.print(f"Flow prompts: {len(result['flow_prompts'])}")
    console.print(f"QA Status: {qa_report.overall_status} ({qa_report.failed} errors, {qa_report.warnings} warnings)")


@app.command()
def script(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Generate script and storyboard for approved topic"""
    settings = load_settings(config)
    console.print(f"[bold blue]Generating script for: {topic}[/bold blue]")

    from src.scripting import run_script_generation
    storyboard = run_script_generation(settings, topic)

    console.print(f"[green]Script generated[/green]")
    console.print(f"Scenes: {len(storyboard.scenes)}")
    console.print(f"Duration: {storyboard.total_duration:.1f}s")
    console.print(f"Words: {storyboard.word_count}")


@app.command()
def prompts(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Generate image prompts and Google Flow video prompts"""
    settings = load_settings(config)
    console.print(f"[bold blue]Generating prompts for: {topic}[/bold blue]")

    from src.image_prompts import run_image_prompts
    from src.flow_prompts import run_flow_prompts

    run_image_prompts(settings, topic)
    console.print("[green]Image prompts generated[/green]")

    run_flow_prompts(settings, topic)
    console.print("[green]Flow prompts generated[/green]")


@app.command()
def tts(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
    voice: str = typer.Option(None, "--voice", help="Override voice"),
):
    """Generate local narration audio"""
    settings = load_settings(config)
    if voice:
        settings.tts.voice = voice
    console.print(f"[bold blue]Generating narration for: {topic}[/bold blue]")
    console.print(f"Engine: {settings.tts.engine}, Voice: {settings.tts.voice}")

    from src.tts import run_tts
    run_tts(settings, topic)

    console.print("[green]Narration generated[/green]")


@app.command()
def cues(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Generate sound design cue sheet"""
    settings = load_settings(config)
    console.print(f"[bold blue]Generating cue sheet for: {topic}[/bold blue]")

    from src.audio import run_cue_sheet
    run_cue_sheet(settings, topic)

    console.print("[green]Cue sheet generated[/green]")


@app.command()
def assemble(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
    version: int = typer.Option(1, "--version", "-v", help="Output version number"),
):
    """Assemble final video from clips and audio"""
    settings = load_settings(config)
    console.print(f"[bold blue]Assembling video for: {topic}[/bold blue]")

    from src.media import run_assembly
    output_path = run_assembly(settings, topic, version)

    console.print(f"[green]Final video: {output_path}[/green]")


@app.command()
def status(
    topic: str = typer.Argument(None, help="Topic slug (optional)"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Show production status for topic or all topics"""
    settings = load_settings(config)
    from src.utils import PathManager
    from src.production import show_status
    path_manager = PathManager(settings, topic) if topic else PathManager(settings)
    show_status(settings, path_manager, topic)


@app.command()
def creative(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Generate creative engine outputs (story blueprint, visual bible, storyboard, prompts) from existing fact-check"""
    settings = load_settings(config)
    console.print(f"[bold blue]Generating creative engine outputs for: {topic}[/bold blue]")

    from src.factcheck.report import TechnicalReport
    from src.utils import PathManager
    from src.creative import (
        create_story_blueprint,
        create_visual_bible,
        create_storyboard,
        create_image_prompts,
        create_flow_prompts,
        run_quality_audit,
    )

    path_manager = PathManager(settings, topic)

    # Load existing technical report
    report_path = path_manager.technical_report_path()
    if not report_path.exists():
        console.print(f"[red]No technical report found for {topic}. Run factcheck first.[/red]")
        raise typer.Exit(1)

    import yaml
    report_data = yaml.safe_load(report_path.read_text())

    # Reconstruct TechnicalReport object
    from src.factcheck.report import TechnicalReport, Component, DiagramSpec
    from src.factcheck.claims import TechnicalClaim
    from src.factcheck.sources import SourceRef
    from datetime import datetime

    claims = [TechnicalClaim.from_dict(c) for c in report_data.get("claims", [])]
    sources = [SourceRef.from_dict(s) for s in report_data.get("sources", [])]
    components = [Component(**c) for c in report_data.get("key_components", [])]
    diagrams = [DiagramSpec(**d) for d in report_data.get("diagrams_needed", [])]

    report = TechnicalReport(
        topic=report_data.get("topic", topic.replace("_", " ")),
        mechanism_summary=report_data.get("mechanism_summary", ""),
        key_components=components,
        operating_principles=report_data.get("operating_principles", []),
        claims=claims,
        uncertainties=report_data.get("uncertainties", []),
        visual_metaphors_to_avoid=report_data.get("visual_metaphors_to_avoid", []),
        diagrams_needed=diagrams,
        sources=sources,
        generated_at=datetime.fromisoformat(report_data.get("generated_at", datetime.utcnow().isoformat())),
    )

    # Run creative engine
    story_blueprint = create_story_blueprint(settings, topic, report, PathManager(settings, topic))
    visual_bible = create_visual_bible(settings, topic, report, story_blueprint, PathManager(settings, topic))
    storyboard = create_storyboard(settings, topic, story_blueprint, visual_bible, report, PathManager(settings, topic))
    image_prompts, image_index = create_image_prompts(settings, topic, storyboard, visual_bible, PathManager(settings, topic))
    flow_prompts = create_flow_prompts(settings, topic, storyboard, visual_bible, PathManager(settings, topic))
    qa_report = run_quality_audit(settings, topic, storyboard, visual_bible, image_prompts, flow_prompts, PathManager(settings, topic))

    console.print(f"[green]Creative engine complete[/green]")
    console.print(f"Story blueprint: {story_blueprint.topic}")
    console.print(f"Visual bible: {len(visual_bible.geometry)} components, {len(visual_bible.materials)} materials")
    console.print(f"Storyboard: {storyboard.scene_count} scenes, {storyboard.total_duration:.1f}s")
    console.print(f"Image prompts: {len(image_prompts)}")
    console.print(f"Flow prompts: {len(flow_prompts)}")
    console.print(f"QA Status: {qa_report.overall_status} ({qa_report.failed} errors, {qa_report.warnings} warnings)")


@app.command()
def qa(
    topic: str = typer.Argument(..., help="Topic slug"),
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Run quality audit on existing creative outputs"""
    settings = load_settings(config)
    console.print(f"[bold blue]Running QA audit for: {topic}[/bold blue]")

    from src.factcheck.report import TechnicalReport
    from src.utils import PathManager
    from src.creative import (
        StoryBlueprint,
        VisualBible,
        Storyboard,
        ImagePrompt,
        FlowPrompt,
        run_quality_audit,
    )

    path_manager = PathManager(settings, topic)

    # Load existing creative outputs
    creative_dir = path_manager.topic_dir() / "creative"

    import yaml
    import json

    # Load story blueprint
    sb_path = creative_dir / "story_blueprint.json"
    if sb_path.exists():
        sb_data = json.loads(sb_path.read_text())
        story_blueprint = StoryBlueprint(**sb_data)
    else:
        console.print("[red]No story blueprint found[/red]")
        raise typer.Exit(1)

    # Load visual bible
    vb_path = creative_dir / "visual_bible.json"
    if vb_path.exists():
        vb_data = json.loads(vb_path.read_text())
        from src.creative.visual_bible import ComponentGeometry, MaterialSpec, LightingPreset, EnvironmentSpec
        vb_data["geometry"] = [ComponentGeometry(**g) for g in vb_data.get("geometry", [])]
        vb_data["materials"] = [MaterialSpec(**m) for m in vb_data.get("materials", [])]
        vb_data["lighting_presets"] = [LightingPreset(**l) for l in vb_data.get("lighting_presets", [])]
        vb_data["environments"] = [EnvironmentSpec(**e) for e in vb_data.get("environments", [])]
        visual_bible = VisualBible(**vb_data)
    else:
        console.print("[red]No visual bible found[/red]")
        raise typer.Exit(1)

    # Load storyboard
    story_path = creative_dir / "storyboard.json"
    if story_path.exists():
        story_data = json.loads(story_path.read_text())
        # Deserialize scenes
        from src.creative.storyboard_director import Scene, CameraSpec, SoundCue
        scenes = []
        for s in story_data.get("scenes", []):
            camera = CameraSpec(**s["camera"]) if "camera" in s else CameraSpec(
                position="", movement="", speed="", lens="", focus="", framing=""
            )
            sound_cues = [SoundCue(**sc) for sc in s.get("sound_cues", [])]
            s["camera"] = camera
            s["sound_cues"] = sound_cues
            scenes.append(Scene(**s))
        story_data["scenes"] = scenes
        storyboard = Storyboard(**story_data)
    else:
        console.print("[red]No storyboard found[/red]")
        raise typer.Exit(1)

    # Load image prompts
    img_dir = path_manager.topic_image_prompts_dir()
    image_prompts = []
    for f in img_dir.glob("REF-*.md"):
        # Parse frontmatter
        content = f.read_text()
        if content.startswith("---"):
            import re
            fm_match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
            if fm_match:
                fm_data = yaml.safe_load(fm_match.group(1))
                # Create minimal ImagePrompt with just required fields for QA
                # Fill in defaults for missing fields
                defaults = {
                    "ref_id": "",
                    "filename": f.name,
                    "purpose": "",
                    "associated_scenes": [],
                    "why_necessary": "",
                    "subject": "",
                    "dimensions": "",
                    "shape_structure": "",
                    "visible_components": [],
                    "material_appearance": "",
                    "component_relationships": "",
                    "viewpoint": "",
                    "camera_angle": "",
                    "camera_height": "",
                    "camera_distance": "",
                    "lens_perspective": "",
                    "focal_point": "",
                    "depth_of_field": "",
                    "vertical_composition": "",
                    "composition": "",
                    "key_lighting": "",
                    "fill_lighting": "",
                    "rim_lighting": "",
                    "environmental_conditions": "",
                    "shadows": "",
                    "reflections": "",
                    "atmosphere": "",
                    "visual_style": "",
                    "consistency_refs": [],
                    "negative_prompt": "",
                    "final_prompt": "",
                }
                defaults.update(fm_data)
                image_prompts.append(ImagePrompt(**defaults))

    # Load flow prompts
    flow_dir = path_manager.topic_flow_prompts_dir()
    flow_prompts = []
    for f in flow_dir.glob("S*.md"):
        content = f.read_text()
        if content.startswith("---"):
            import re
            fm_match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
            if fm_match:
                fm_data = yaml.safe_load(fm_match.group(1))
                flow_prompts.append(FlowPrompt(**fm_data))

    # Run QA
    qa_report = run_quality_audit(settings, topic, storyboard, visual_bible, image_prompts, flow_prompts, PathManager(settings, topic))

    console.print(f"[green]QA Audit complete[/green]")
    console.print(f"Status: {qa_report.overall_status}")
    console.print(f"Checks: {qa_report.total_checks} | Passed: {qa_report.passed} | Failed: {qa_report.failed} | Warnings: {qa_report.warnings}")


@app.command()
def init(
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
    force: bool = typer.Option(False, "--force", help="Overwrite existing"),
):
    """Initialize project structure"""
    if config.exists() and not force:
        console.print(f"[yellow]Config exists: {config}[/yellow]")
        console.print("Use --force to overwrite")
        raise typer.Exit(1)

    from src.config import Settings as SettingsClass
    default = SettingsClass()
    import yaml
    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text(yaml.dump(default.model_dump(), sort_keys=False))
    console.print(f"[green]Created {config}[/green]")

    dirs = [
        "production", "outputs", "assets", "assets/diagrams",
        "assets/sfx", "assets/music", "cache", "logs", "tmp",
        "tests/fixtures",
    ]
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
    console.print("[green]Project directories created[/green]")


@app.command()
def validate(
    config: Path = typer.Option(Path("config/config.yaml"), "--config", "-c"),
):
    """Validate configuration"""
    settings = load_settings(config)
    errors = settings.validate_consistency()
    if errors:
        console.print("[red]Validation errors:[/red]")
        for err in errors:
            console.print(f"  - {err}")
        raise typer.Exit(1)
    console.print("[green]Configuration valid[/green]")


if __name__ == "__main__":
    app()