FROM odoo:17.0@sha256:8779f8157ddcc37b84014c94646073f46fd4ad776b7a5d95fc3b0dc73a24a8fa

USER root
COPY addons/ /mnt/extra-addons/
RUN chown -R odoo:odoo /mnt/extra-addons
USER odoo
