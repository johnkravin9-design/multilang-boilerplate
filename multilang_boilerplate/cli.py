import click
import os
import yaml
from jinja2 import Environment, FileSystemLoader


@click.command()
@click.option('--project-name', '-n', required=True, help='Project name')
@click.option(
    '--languages', '-l',
    multiple=True,
    type=str,
    help='Languages to include (space-separated or repeated, e.g. --languages "python web shell")'
)
@click.option('--backend', type=click.Choice(['fastapi', 'springboot', 'express']), default='fastapi', help='Backend framework')
@click.option('--frontend', type=click.Choice(['react', 'vue', 'vanilla']), default='react', help='Frontend framework')
@click.option('--output', '-o', default='.', help='Output directory')
def main(project_name, languages, backend, frontend, output):
    """Generate multi-language monorepo boilerplate"""

    # Normalize languages (allow both space-separated and repeated flags)
    all_langs = []
    for lang in languages:
        all_langs.extend(lang.split())
    languages = all_langs or ['python']  # fallback default

    click.echo(f"🚀 Generating {project_name} monorepo with: {', '.join(languages)}")

    # Load config - use absolute path for reliability
    base_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_dir, '..', 'config.yaml')

    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        click.echo("❌ Error: config.yaml not found. Please ensure config.yaml exists in project root.")
        return

    # Setup Jinja2 environment
    template_dir = os.path.join(base_dir, '..', 'templates')
    env = Environment(loader=FileSystemLoader(template_dir), trim_blocks=True, lstrip_blocks=True)

    template_vars = {
        'project_name': project_name,
        'languages': languages,
        'backend': backend,
        'frontend': frontend,
        'package_name': project_name.lower().replace('-', '_'),
        'config': config,
    }

    # Ensure output directory exists
    os.makedirs(output, exist_ok=True)

    # Generate root files (docker-compose.yml)
    try:
        docker_template = env.get_template('docker-compose.yml.j2')
        docker_output = os.path.join(output, 'docker-compose.yml')
        with open(docker_output, 'w') as f:
            f.write(docker_template.render(**template_vars))
        click.echo(f"📄 Generated: docker-compose.yml")
    except Exception as e:
        click.echo(f"⚠️  Warning: Could not generate docker-compose.yml: {e}")

    # Generate language-specific folders and files
    generated_count = 0
    for lang in languages:
        if lang in config.get('languages', {}):
            lang_config = config['languages'][lang]
            lang_dir = os.path.join(output, lang_config['folder'])
            os.makedirs(lang_dir, exist_ok=True)

            click.echo(f"📁 Creating {lang} service in {lang_config['folder']}")

            # Generate templates for this language
            for template_file in lang_config.get('templates', []):
                template_path = f"{lang}/{template_file}.j2"
                output_path = os.path.join(lang_dir, template_file)

                try:
                    template = env.get_template(template_path)
                    os.makedirs(os.path.dirname(output_path), exist_ok=True)
                    with open(output_path, 'w') as f:
                        f.write(template.render(**template_vars))
                    click.echo(f"   ✅ {template_file}")
                    generated_count += 1
                except Exception as e:
                    click.echo(f"   ⚠️  Skipping {template_file}: {e}")
        else:
            click.echo(f"⚠️  Warning: Language '{lang}' not configured in config.yaml")

    click.echo(f"\n✅ Successfully generated {generated_count} files!")
    click.echo(f"📂 Monorepo created at: {os.path.abspath(output)}")
    click.echo("\n🚀 Next steps:")
    click.echo(f"1. cd {output}")
    click.echo("2. Review generated files")
    click.echo("3. Install dependencies and run: docker-compose up -d")
    click.echo("4. Check README.md for service-specific setup")


if __name__ == '__main__':
    main()
