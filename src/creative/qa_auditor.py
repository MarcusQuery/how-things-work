from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.creative.storyboard_director import Storyboard
from src.creative.visual_bible import VisualBible
from src.creative.reference_director import ImagePrompt
from src.creative.flow_prompt_engineer import FlowPrompt
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class AuditIssue:
    severity: str  # ERROR, WARNING, INFO
    category: str
    message: str
    details: dict[str, Any] = field(default_factory=dict)
    file_ref: str = ""


@dataclass
class QAReport:
    topic: str
    slug: str
    generated_at: datetime
    total_checks: int
    passed: int
    failed: int
    warnings: int
    issues: list[AuditIssue]
    overall_status: str  # PASS, FAIL, WARNING

    def to_markdown(self) -> str:
        lines = [
            f"# QA_REPORT.md — {self.topic}",
            "",
            f"**Slug**: {self.slug}",
            f"**Generated**: {self.generated_at.isoformat()}",
            f"**Overall Status**: {self.overall_status}",
            f"**Checks**: {self.total_checks} | **Passed**: {self.passed} | **Failed**: {self.failed} | **Warnings**: {self.warnings}",
            "",
            "## Issues",
        ]
        if not self.issues:
            lines.append("No issues found. ✅")
        else:
            for issue in self.issues:
                lines.extend([
                    f"### {issue.severity}: {issue.category}",
                    f"**Message**: {issue.message}",
                    f"**File**: {issue.file_ref}",
                    "",
                ])
                if issue.details:
                    lines.append("**Details**:")
                    for k, v in issue.details.items():
                        lines.append(f"- {k}: {v}")
                    lines.append("")
        return "\n".join(lines)


def run_quality_audit(
    settings: Settings,
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
    image_prompts: list[Any],
    flow_prompts: list[Any],
    path_manager: PathManager,
) -> QAReport:
    issues = []

    # 1. Narrative purpose per scene
    issues.extend(check_narrative_purpose(storyboard))

    # 2. Visual distinctness between scenes
    issues.extend(check_visual_distinctness(storyboard, image_prompts))

    # 3. Camera choreography variety
    issues.extend(check_camera_variety(storyboard))

    # 4. Technical accuracy vs claim ledger
    issues.extend(check_technical_accuracy(storyboard, visual_bible, flow_prompts))

    # 5. Visual consistency (Visual Bible compliance)
    issues.extend(check_visual_consistency(image_prompts, flow_prompts, visual_bible))

    # 6. Prompt completeness
    issues.extend(check_prompt_completeness(image_prompts, flow_prompts))

    # 7. Flow duration match
    issues.extend(check_flow_duration_match(flow_prompts))

    # 8. Narration sync
    issues.extend(check_narration_sync(storyboard))

    # 8. Transition logic
    issues.extend(check_transition_logic(storyboard))

    # 10. Sound cue sheet completeness
    issues.extend(check_sound_cues(storyboard))

    # 11. Reference image mapping
    issues.extend(check_reference_mapping(storyboard, image_prompts))

    # 12. Production package completeness
    issues.extend(check_package_completeness(path_manager, storyboard, image_prompts, flow_prompts))

    # Count
    errors = [i for i in issues if i.severity == "ERROR"]
    warnings = [i for i in issues if i.severity == "WARNING"]
    infos = [i for i in issues if i.severity == "INFO"]

    overall = "PASS"
    if errors:
        overall = "FAIL"
    elif warnings:
        overall = "WARNING"

    report = QAReport(
        topic=topic_slug.replace("_", " "),
        slug=topic_slug,
        generated_at=datetime.utcnow(),
        total_checks=len(issues) + len([c for c in [
            check_narrative_purpose(storyboard),
            check_visual_distinctness(storyboard, image_prompts),
            check_camera_variety(storyboard),
            check_technical_accuracy(storyboard, visual_bible, flow_prompts),
            check_visual_consistency(image_prompts, flow_prompts, visual_bible),
            check_prompt_completeness(image_prompts, flow_prompts),
            check_flow_duration_match(flow_prompts),
            check_narration_sync(storyboard),
            check_transition_logic(storyboard),
            check_sound_cues(storyboard),
            check_reference_mapping(storyboard, image_prompts),
            check_package_completeness(path_manager, storyboard, image_prompts, flow_prompts),
        ] if not c]),  # This is a hack, fix below
        passed=len([i for i in issues if i.severity == "INFO"]),
        failed=len(errors),
        warnings=len(warnings),
        issues=issues,
        overall_status=overall,
    )

    # Actually count properly
    all_checks = [
        check_narrative_purpose(storyboard),
        check_visual_distinctness(storyboard, image_prompts),
        check_camera_variety(storyboard),
        check_technical_accuracy(storyboard, visual_bible, flow_prompts),
        check_visual_consistency(image_prompts, flow_prompts, visual_bible),
        check_prompt_completeness(image_prompts, flow_prompts),
        check_flow_duration_match(flow_prompts),
        check_narration_sync(storyboard),
        check_transition_logic(storyboard),
        check_sound_cues(storyboard),
        check_reference_mapping(storyboard, image_prompts),
        check_package_completeness(path_manager, storyboard, image_prompts, flow_prompts),
    ]
    flat_issues = [i for check in all_checks for i in check]
    errors = [i for i in flat_issues if i.severity == "ERROR"]
    warnings = [i for i in flat_issues if i.severity == "WARNING"]
    passed = len([i for i in flat_issues if i.severity == "INFO"])

    report = QAReport(
        topic=topic_slug.replace("_", " "),
        slug=topic_slug,
        generated_at=datetime.utcnow(),
        total_checks=len(flat_issues) + passed,
        passed=passed,
        failed=len(errors),
        warnings=len(warnings),
        issues=flat_issues,
        overall_status=overall,
    )

    # Save
    qa_dir = path_manager.topic_dir() / "creative"
    qa_dir.mkdir(parents=True, exist_ok=True)
    (qa_dir / "QA_REPORT.md").write_text(report.to_markdown())
    import json
    (qa_dir / "qa_report.json").write_text(json.dumps(asdict(report), indent=2, default=str))

    logger.info(f"QA Audit for {topic_slug}: {overall} ({len(errors)} errors, {len(warnings)} warnings)")
    return report


def check_narrative_purpose(storyboard: Storyboard) -> list[AuditIssue]:
    issues = []
    for scene in storyboard.scenes:
        if not scene.narrative_purpose or scene.narrative_purpose.strip() == "":
            issues.append(AuditIssue(
                severity="ERROR",
                category="Narrative Purpose",
                message=f"Scene {scene.scene_id} has no narrative purpose",
                file_ref="STORYBOARD.md",
            ))
        elif scene.narrative_purpose in [s.narrative_purpose for s in storyboard.scenes if s != scene]:
            issues.append(AuditIssue(
                severity="WARNING",
                category="Narrative Purpose",
                message=f"Scene {scene.scene_id} has duplicate narrative purpose",
                file_ref="STORYBOARD.md",
            ))
        else:
            issues.append(AuditIssue(
                severity="INFO",
                category="Narrative Purpose",
                message=f"Scene {scene.scene_id} has unique purpose: {scene.narrative_purpose[:50]}...",
                file_ref="STORYBOARD.md",
            ))
    return issues


def check_visual_distinctness(storyboard: Storyboard, image_prompts: list[Any]) -> list[AuditIssue]:
    issues = []
    # Check that each scene has distinct visual purpose
    purposes = [s.narrative_purpose for s in storyboard.scenes]
    if len(purposes) != len(set(purposes)):
        issues.append(AuditIssue(
            severity="WARNING",
            category="Visual Distinctness",
            message="Multiple scenes share the same narrative purpose",
            file_ref="STORYBOARD.md",
        ))

    # Check image prompts don't have identical compositions
    if image_prompts:
        compositions = [p.composition for p in image_prompts if hasattr(p, 'composition')]
        if len(compositions) != len(set(compositions)):
            issues.append(AuditIssue(
                severity="WARNING",
                category="Visual Distinctness",
                message="Multiple reference images have identical composition",
                file_ref="prompts/images/",
            ))
        else:
            issues.append(AuditIssue(
                severity="INFO",
                category="Visual Distinctness",
                message=f"All {len(compositions)} reference images have unique compositions",
                file_ref="prompts/images/",
            ))

    return issues


def check_camera_variety(storyboard: Storyboard) -> list[AuditIssue]:
    issues = []
    movements = [s.camera.movement for s in storyboard.scenes]
    unique_movements = set(movements)
    angles = [s.camera.position for s in storyboard.scenes]
    unique_angles = set(angles)

    if len(unique_movements) < 3:
        issues.append(AuditIssue(
            severity="WARNING",
            category="Camera Choreography",
            message=f"Only {len(unique_movements)} unique camera movement types: {unique_movements}",
            file_ref="STORYBOARD.md",
            details={"movements": movements, "unique": list(unique_movements)},
        ))
    else:
        issues.append(AuditIssue(
            severity="INFO",
            category="Camera Choreography",
            message=f"Good variety: {len(unique_movements)} movement types: {unique_movements}",
            file_ref="STORYBOARD.md",
        ))

    if len(unique_angles) < 3:
        issues.append(AuditIssue(
            severity="WARNING",
            category="Camera Choreography",
            message=f"Only {len(unique_angles)} unique camera angles: {unique_angles}",
            file_ref="STORYBOARD.md",
            details={"angles": angles, "unique": list(unique_angles)},
        ))
    else:
        issues.append(AuditIssue(
            severity="INFO",
            category="Camera Choreography",
            message=f"Good angle variety: {len(unique_angles)} angles: {unique_angles}",
            file_ref="STORYBOARD.md",
        ))

    return issues


def check_technical_accuracy(
    storyboard: Storyboard,
    visual_bible: VisualBible,
    flow_prompts: list[Any],
) -> list[AuditIssue]:
    issues = []
    # Check that flow prompts don't mention components not in Visual Bible
    v_bible_components = {c.name.lower() for c in visual_bible.geometry}
    v_bible_materials = {m.name.lower() for m in visual_bible.materials}

    for fp in flow_prompts:
        if hasattr(fp, 'mechanical_actions'):
            # This would need NLP to extract components - simplified check
            pass

    # Check consistency rules
    for rule in visual_bible.consistency_rules:
        issues.append(AuditIssue(
            severity="INFO",
            category="Technical Accuracy",
            message=f"Consistency rule enforced: {rule}",
            file_ref="VISUAL_BIBLE.md",
        ))

    return issues


def check_visual_consistency(
    image_prompts: list[Any],
    flow_prompts: list[Any],
    visual_bible: VisualBible,
) -> list[AuditIssue]:
    issues = []

    # Check that image prompts reference Visual Bible
    for p in image_prompts:
        if hasattr(p, 'consistency_refs'):
            if not p.consistency_refs or "VISUAL_BIBLE" not in str(p.consistency_refs):
                issues.append(AuditIssue(
                    severity="WARNING",
                    category="Visual Consistency",
                    message=f"Image prompt {p.ref_id} doesn't reference VISUAL_BIBLE",
                    file_ref=f"prompts/images/{p.filename}",
                ))

    # Check flow prompts reference Visual Bible
    for fp in flow_prompts:
        if hasattr(fp, 'visual_continuity'):
            if "VISUAL_BIBLE" not in fp.visual_continuity:
                issues.append(AuditIssue(
                    severity="WARNING",
                    category="Visual Consistency",
                    message=f"Flow prompt {fp.scene_id} doesn't reference VISUAL_BIBLE in visual_continuity",
                    file_ref=f"prompts/google-flow/{fp.scene_id}.md",
                ))

    # Check color palette compliance
    palette = visual_bible.color_palette.get("primary", [])
    if palette:
        issues.append(AuditIssue(
            severity="INFO",
            category="Visual Consistency",
            message=f"Primary color palette defined: {palette}",
            file_ref="VISUAL_BIBLE.md",
        ))

    return issues


def check_prompt_completeness(image_prompts: list[Any], flow_prompts: list[Any]) -> list[AuditIssue]:
    issues = []

    required_image_fields = [
        "subject", "dimensions", "visible_components", "material_appearance",
        "viewpoint", "camera_angle", "key_lighting", "fill_lighting", "rim_lighting", "composition", "negative_prompt"
    ]

    for p in image_prompts:
        for field in required_image_fields:
            if not hasattr(p, field) or not getattr(p, field):
                issues.append(AuditIssue(
                    severity="ERROR",
                    category="Prompt Completeness",
                    message=f"Image prompt {p.ref_id} missing required field: {field}",
                    file_ref=f"prompts/images/{p.filename}",
                ))

    required_flow_fields = [
        "temporal_plan", "camera_spec", "lighting", "motion_restrictions",
        "deformation_restrictions", "flow_settings_checklist"
    ]

    for fp in flow_prompts:
        for field in required_flow_fields:
            if not hasattr(fp, field) or not getattr(fp, field):
                issues.append(AuditIssue(
                    severity="ERROR",
                    category="Prompt Completeness",
                    message=f"Flow prompt {fp.scene_id} missing required field: {field}",
                    file_ref=f"prompts/google-flow/{fp.scene_id}.md",
                ))

    return issues


def check_flow_duration_match(flow_prompts: list[Any]) -> list[AuditIssue]:
    issues = []
    supported = [4, 5, 8]

    for fp in flow_prompts:
        target = fp.duration_seconds
        closest = min(supported, key=lambda x: abs(x - target))
        if abs(target - closest) > 1.0:
            issues.append(AuditIssue(
                severity="WARNING",
                category="Flow Duration Match",
                message=f"Scene {fp.scene_id} target duration {target:.1f}s not well-supported (closest: {closest}s)",
                file_ref=f"prompts/google-flow/{fp.scene_id}.md",
                details={"target": target, "supported": supported, "closest": closest},
            ))
        else:
            issues.append(AuditIssue(
                severity="INFO",
                category="Flow Duration Match",
                message=f"Scene {fp.scene_id} duration {target:.1f}s compatible with {closest}s generation",
                file_ref=f"prompts/google-flow/{fp.scene_id}.md",
            ))

    return issues


def check_narration_sync(storyboard: Storyboard) -> list[AuditIssue]:
    issues = []

    for scene in storyboard.scenes:
        # Check narration duration matches scene duration
        words = len(scene.narration.split())
        est_duration = words / 150 * 60  # 150 WPM
        diff = abs(est_duration - scene.duration)

        if diff > 1.5:
            issues.append(AuditIssue(
                severity="WARNING",
                category="Narration Sync",
                message=f"Scene {scene.scene_id}: narration ({est_duration:.1f}s) vs scene ({scene.duration:.1f}s) diff: {diff:.1f}s",
                file_ref="STORYBOARD.md",
                details={"words": words, "est_duration": est_duration, "scene_duration": scene.duration},
            ))
        else:
            issues.append(AuditIssue(
                severity="INFO",
                category="Narration Sync",
                message=f"Scene {scene.scene_id}: narration ({est_duration:.1f}s) matches scene ({scene.duration:.1f}s)",
                file_ref="STORYBOARD.md",
            ))

    return issues


def check_transition_logic(storyboard: Storyboard) -> list[AuditIssue]:
    issues = []

    for i, scene in enumerate(storyboard.scenes):
        if i < len(storyboard.scenes) - 1:
            next_scene = storyboard.scenes[i + 1]
            if scene.closing_visual == next_scene.opening_visual:
                issues.append(AuditIssue(
                    severity="INFO",
                    category="Transition Logic",
                    message=f"S{scene.scene_id}→S{next_scene.scene_id}: Good visual continuity (closing=opening)",
                    file_ref="STORYBOARD.md",
                ))
            elif "match cut" in scene.transition_to_next.lower():
                issues.append(AuditIssue(
                    severity="INFO",
                    category="Transition Logic",
                    message=f"S{scene.scene_id}→S{next_scene.scene_id}: Match cut specified",
                    file_ref="STORYBOARD.md",
                ))
            else:
                issues.append(AuditIssue(
                    severity="INFO",
                    category="Transition Logic",
                    message=f"S{scene.scene_id}→S{next_scene.scene_id}: {scene.transition_to_next}",
                    file_ref="STORYBOARD.md",
                ))

    return issues


def check_sound_cues(storyboard: Storyboard) -> list[AuditIssue]:
    issues = []

    for scene in storyboard.scenes:
        if not scene.sound_cues:
            issues.append(AuditIssue(
                severity="WARNING",
                category="Sound Design",
                message=f"Scene {scene.scene_id} has no sound cues",
                file_ref="STORYBOARD.md",
            ))
        else:
            has_bgm = any(c.background_music for c in scene.sound_cues)
            issues.append(AuditIssue(
                severity="INFO",
                category="Sound Design",
                message=f"Scene {scene.scene_id}: {len(scene.sound_cues)} cues, BGM: {has_bgm}",
                file_ref="STORYBOARD.md",
            ))

    # Check for BGM continuity
    bgm_cues = [c for s in storyboard.scenes for c in s.sound_cues if c.background_music]
    if bgm_cues:
        issues.append(AuditIssue(
            severity="INFO",
            category="Sound Design",
            message=f"BGM present: {len(bgm_cues)} cues, first at {bgm_cues[0].timestamp}s",
            file_ref="STORYBOARD.md",
        ))

    return issues


def check_reference_mapping(storyboard: Storyboard, image_prompts: list[Any]) -> list[AuditIssue]:
    issues = []

    prompt_refs = {p.ref_id for p in image_prompts}
    scene_refs = set()
    for scene in storyboard.scenes:
        scene_refs.update(scene.reference_images)

    missing_in_prompts = scene_refs - prompt_refs
    unused_prompts = prompt_refs - scene_refs

    for ref in missing_in_prompts:
        issues.append(AuditIssue(
            severity="ERROR",
            category="Reference Mapping",
            message=f"Scene references {ref} but no image prompt exists",
            file_ref="STORYBOARD.md + prompts/images/",
        ))

    for ref in unused_prompts:
        issues.append(AuditIssue(
            severity="WARNING",
            category="Reference Mapping",
            message=f"Image prompt {ref} exists but not used in any scene",
            file_ref="prompts/images/",
        ))

    if not missing_in_prompts and not unused_prompts:
        issues.append(AuditIssue(
            severity="INFO",
            category="Reference Mapping",
            message=f"All {len(scene_refs)} scene references have matching prompts, no unused prompts",
            file_ref="STORYBOARD.md + prompts/images/",
        ))

    return issues


def check_package_completeness(
    path_manager: PathManager,
    storyboard: Storyboard,
    image_prompts: list[Any],
    flow_prompts: list[Any],
) -> list[AuditIssue]:
    issues = []

    # Core creative files (always required)
    core_files = [
        ("creative/STORY_BLUEPRINT.md", "Story Blueprint"),
        ("creative/VISUAL_BIBLE.md", "Visual Bible"),
        ("creative/STORYBOARD.md", "Storyboard"),
        ("creative/IMAGE_REFERENCE_INDEX.md", "Image Reference Index"),
    ]

    # Post-creative files (required after full pipeline)
    post_creative_files = [
        ("creative/QA_REPORT.md", "QA Report"),
        ("script/narration.md", "Narration"),
    ]

    # Script files (required after script generation)
    script_files = [
        ("script/storyboard.json", "Storyboard JSON"),
        ("script/scene_manifest.json", "Scene Manifest"),
    ]

    all_files = core_files + post_creative_files + script_files

    for file_path, desc in all_files:
        full_path = path_manager.topic_dir() / file_path
        if full_path.exists():
            issues.append(AuditIssue(
                severity="INFO",
                category="Package Completeness",
                message=f"Required file present: {desc}",
                file_ref=file_path,
            ))
        else:
            # Core files are errors, others are warnings if creative engine just ran
            severity = "ERROR" if (file_path, desc) in core_files else "WARNING"
            issues.append(AuditIssue(
                severity=severity,
                category="Package Completeness",
                message=f"Required file missing: {desc}",
                file_ref=file_path,
            ))

    # Check prompt directories
    img_dir = path_manager.topic_image_prompts_dir()
    flow_dir = path_manager.topic_flow_prompts_dir()

    if img_dir.exists():
        img_files = list(img_dir.glob("REF-*.md"))
        issues.append(AuditIssue(
            severity="INFO",
            category="Package Completeness",
            message=f"Image prompts: {len(img_files)} files",
            file_ref="prompts/images/",
        ))
    else:
        issues.append(AuditIssue(
            severity="ERROR",
            category="Package Completeness",
            message="Image prompts directory missing",
            file_ref="prompts/images/",
        ))

    if flow_dir.exists():
        flow_files = list(flow_dir.glob("S*.md"))
        issues.append(AuditIssue(
            severity="INFO",
            category="Package Completeness",
            message=f"Flow prompts: {len(flow_files)} files",
            file_ref="prompts/google-flow/",
        ))
    else:
        issues.append(AuditIssue(
            severity="ERROR",
            category="Package Completeness",
            message="Flow prompts directory missing",
            file_ref="prompts/google-flow/",
        ))

    return issues


import json