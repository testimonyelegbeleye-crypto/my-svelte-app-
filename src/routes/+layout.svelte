<script>
	import favicon from '$lib/assets/favicon.svg';
	import './app.css'; // <--- CHANGE FROM '../app.css' TO './app.css'

	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

{@render children()}
