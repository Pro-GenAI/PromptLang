# Copyright (c) Praneeth Vadlapati

import pyperclip


def print_progress(chr='.'):
	if chr == 0 and type(chr) == int:
		return
	if type(chr) == bool:
		chr = '.' if chr else ','
	print(chr, end='', flush=True)

def print_error(err=None, chr='!'):
	print_progress(chr)

def extract_data(response, tag=None, forced=True):
	response = str(response).strip()  # create a copy

	if tag:
		open_tag = f'<{tag}>'
		if open_tag not in response:
			raise Exception(f'Tag "{tag}" not found in the response')
		start = response.rfind(open_tag) + len(open_tag)

		close_tag = f'</{tag}>'
		end = response.find(close_tag, start) if close_tag in response[start:] else len(response)
		response = response[start:end].strip()
	if forced and '`' not in response:
		return None
	if '```csv' in response:
		response = response.replace('```csv', '```').strip()
	if '```' in response:
		response = response.split('```')[1].strip()
	elif '`' in response:
		response = response.split('`')[1].strip()
	return response


def get_lm_response(messages, max_retries=3):
	if not isinstance(messages, str):
		messages = '\n'.join(message['content'] for message in messages)
	pyperclip.copy(messages)
	while input('Question copied. Copy the response, then enter Y: ').strip().lower() != 'y':
		pass
	return pyperclip.paste().strip()
