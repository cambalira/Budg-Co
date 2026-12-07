-- Budg&Co : base de données du serveur (Supabase)
-- À coller UNE SEULE FOIS dans Supabase > SQL Editor > New query, puis cliquer sur « Run ».

-- 1. Les fiches des comptes (prénom, nom, choix « offres par e-mail »)
create table if not exists public.profils (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  prenom     text not null default '',
  nom        text not null default '',
  newsletter boolean not null default false,
  consent_at timestamptz not null default now(),
  created_at timestamptz not null default now(),
  plan       text
);

-- 2. Le budget de chaque compte (salaire, catégories, dépenses, objectifs…)
create table if not exists public.budgets (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  data       jsonb not null,
  updated_at timestamptz not null default now()
);

-- 3. Le journal des inscriptions et connexions
create table if not exists public.connexions (
  id      bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  type    text not null,
  at      timestamptz not null default now()
);

-- 4. Sécurité : chaque personne ne voit et ne modifie QUE ses propres lignes
alter table public.profils    enable row level security;
alter table public.budgets    enable row level security;
alter table public.connexions enable row level security;

drop policy if exists "profil : le propriétaire" on public.profils;
create policy "profil : le propriétaire" on public.profils
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

drop policy if exists "budget : le propriétaire" on public.budgets;
create policy "budget : le propriétaire" on public.budgets
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

drop policy if exists "connexions : le propriétaire" on public.connexions;
create policy "connexions : le propriétaire" on public.connexions
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 5. Création automatique de la fiche à l'inscription
create or replace function public.creer_profil() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profils (user_id, prenom, nom, newsletter)
  values (new.id,
          coalesce(new.raw_user_meta_data->>'prenom', ''),
          coalesce(new.raw_user_meta_data->>'nom', ''),
          coalesce((new.raw_user_meta_data->>'newsletter')::boolean, false))
  on conflict (user_id) do nothing;
  return new;
end $$;

drop trigger if exists sur_inscription on auth.users;
create trigger sur_inscription after insert on auth.users
  for each row execute function public.creer_profil();

-- 6. « J'ai oublié mon e-mail » : renvoie l'adresse masquée (ex. l••@gmail.com)
create or replace function public.trouver_compte(p_prenom text, p_nom text) returns text
language sql security definer stable set search_path = public, auth as $$
  select left(u.email, 1) || '••' || substring(u.email from position('@' in u.email))
  from public.profils p join auth.users u on u.id = p.user_id
  where lower(trim(p.prenom)) = lower(trim(p_prenom))
    and lower(trim(p.nom))    = lower(trim(p_nom))
  limit 1
$$;
grant execute on function public.trouver_compte(text, text) to anon, authenticated;
