admin = env.ref('base.user_admin')
team = env['crm.team'].search([], limit=1)

for w in env['website'].search([]):
    vals = {}
    if 'crm_default_user_id' in w._fields:
        vals['crm_default_user_id'] = admin.id
    if 'crm_default_team_id' in w._fields and team:
        vals['crm_default_team_id'] = team.id
    if vals:
        w.write(vals)

for v in env['ir.ui.view'].search([('key', '=', 'website.contactus')]):
    if v.website_id and 'mail.mail' in (v.arch_db or ''):
        v.unlink()

for l in env['crm.lead'].search([]):
    l.write({'user_id': l.user_id.id or admin.id, 'type': 'opportunity'})

env.cr.commit()
print('FIX_OK - Opportunites:', env['crm.lead'].search_count([('type', '=', 'opportunity')]))
