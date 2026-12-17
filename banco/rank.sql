-- Rank público do joguinho "Chico, o Protagonista". Isolado: não referencia nenhuma tabela do app.
-- Já aplicado no projeto evolution-strava (migração jogo_chico_rank).
create table public.chico_pontos (
  id bigint generated always as identity primary key,
  versao smallint not null default 1 check (versao between 1 and 99),
  nome text not null check (char_length(btrim(nome)) between 1 and 12 and nome = btrim(nome) and nome !~ '[<>[:cntrl:]]'),
  -- teto: nem jogando perfeito passa disso
  pontos integer not null check (pontos between 1 and 25000),
  mortas smallint not null check (mortas between 0 and 999),
  criado_em timestamptz not null default now()
);
create index chico_pontos_rank on public.chico_pontos (versao, pontos desc);
create index chico_pontos_criado on public.chico_pontos (criado_em);

alter table public.chico_pontos enable row level security;
revoke all on public.chico_pontos from anon, authenticated;
grant select (id, versao, nome, pontos, mortas, criado_em) on public.chico_pontos to anon, authenticated;
grant insert (versao, nome, pontos, mortas) on public.chico_pontos to anon, authenticated;
create policy "rank é público" on public.chico_pontos for select to anon, authenticated using (true);
create policy "qualquer um manda pontos" on public.chico_pontos for insert to anon, authenticated with check (true);

-- freio contra spam: no máximo 300 por hora no total
create function public.chico_freio() returns trigger language plpgsql security invoker set search_path = '' as $$
begin
  if (select count(*) from public.chico_pontos where criado_em > now() - interval '1 hour') >= 300 then
    raise exception 'Muita gente lixando agora, tenta daqui a pouco';
  end if;
  return new;
end $$;
revoke all on function public.chico_freio() from public, anon, authenticated;
create trigger chico_freio before insert on public.chico_pontos for each row execute function public.chico_freio();

-- melhor pontuação de cada nome
create view public.chico_rank with (security_invoker = true) as
  select distinct on (versao, lower(nome)) versao, nome, pontos, mortas, criado_em
  from public.chico_pontos order by versao, lower(nome), pontos desc, id;
revoke all on public.chico_rank from anon, authenticated;
grant select on public.chico_rank to anon, authenticated;
